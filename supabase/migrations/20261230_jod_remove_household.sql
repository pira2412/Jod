-- ลบระบบกองกลางและของบ้านถาวร (เจ้าของสั่ง 29 ธ.ค. 2026) และคอลัมน์ที่ไม่มีโค้ดไหนอ่าน
-- ติดตั้งหลังเว็บเวอร์ชันใหม่ขึ้นแล้วเท่านั้น เวอร์ชันเก่ายังเรียกฟังก์ชันที่ลบตรงนี้
do $$begin if exists (select 1 from public.jod_profiles where household_id is not null) or exists (select 1 from public.jod_records where ever_shared) then
  raise exception 'มีคนใช้กองกลางหรือรายการของบ้านอยู่ ตรวจก่อนลบ'; end if; end$$;
drop function public.jod_household_code(), public.jod_household_join(text), public.jod_household_leave(), public.jod_pot_set(numeric, date), public.jod_pull(bigint, bigint, uuid);
alter table public.jod_profiles drop column household_id;
drop table public.jod_households;
drop index public.jod_records_shared;
alter table public.jod_records drop column shared, drop column ever_shared, drop column kind, drop column spent_on, drop column amount;

create function public.jod_pull(since bigint) returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare u uuid := auth.uid(); mine jsonb;
begin
  if u is null then raise exception 'not signed in' using errcode = '42501'; end if;
  select coalesce(jsonb_agg(jsonb_build_object('key', key, 'data', data, 'ts', ts, 'rev', rev, 'deleted', deleted) order by rev), '[]') into mine
    from (select * from public.jod_records where owner = u and rev > since order by rev limit 1000) q;
  return jsonb_build_object('name', (select name from public.jod_profiles where id = u), 'mine', mine);
end $$;
revoke execute on function public.jod_pull(bigint) from public, anon;
grant execute on function public.jod_pull(bigint) to authenticated;

create or replace function public.jod_push(items jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare u uuid := auth.uid(); it jsonb; d jsonb; k text; del boolean; amt numeric; bad jsonb := '[]';
  lim bigint := (extract(epoch from now()) * 1000)::bigint + 60000; cnt int; sz bigint;
begin
  if u is null then raise exception 'not signed in' using errcode = '42501'; end if;
  if not exists (select 1 from public.jod_members where id = u) then raise exception 'not a member' using errcode = '42501'; end if;
  if jsonb_typeof(items) is distinct from 'array' or jsonb_array_length(items) > 500 then raise exception 'bad batch' using errcode = '22023'; end if;
  perform pg_advisory_xact_lock(hashtextextended(u::text, 0));
  select count(*), coalesce(sum(pg_column_size(data)), 0) into cnt, sz from public.jod_records where owner = u;
  if cnt > 100000 or sz > 20000000 then raise exception 'too many records' using errcode = '54000'; end if;
  for it in select value from jsonb_array_elements(items) loop
    begin
      k := it->>'key'; d := it->'data'; del := coalesce((it->>'deleted')::boolean, false);
      if split_part(k, ':', 1) not in ('e','cat','icat','acc','plan','rec','prefs','inc','order','ast','debt','nw') or char_length(k) > 80 then raise exception 'bad key'; end if;
      if del then d := null;
      else
        if jsonb_typeof(d) is distinct from 'object' or pg_column_size(d) > 8000 then raise exception 'bad data'; end if;
        if k like 'e:%' then
          amt := (d->>'amt')::numeric;
          if (d->>'d')::date is null or amt is null or amt <= 0 or amt > 1e11 or coalesce(d->>'t','') not in ('x','i','t') then raise exception 'bad entry'; end if;
        end if;
      end if;
      insert into public.jod_records as r (owner, key, data, ts, rev, deleted)
      values (u, k, d, least((it->>'ts')::bigint, lim), nextval('public.jod_rev'), del)
      on conflict (owner, key) do update set data = excluded.data, ts = excluded.ts, rev = excluded.rev, deleted = excluded.deleted
      where excluded.ts >= r.ts;
    exception when others then bad := bad || jsonb_build_array(it->>'key');
    end;
  end loop;
  return jsonb_build_object('rejected', bad);
end $$;
