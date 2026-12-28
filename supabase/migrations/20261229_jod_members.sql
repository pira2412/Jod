-- ผู้ใช้ได้ไม่เกิน 5 คน คนใหม่ต้องมีรหัสสมัครจากผู้ดูแล ใช้ได้ 1 ครั้งภายใน 7 วัน
create table public.jod_members(
  id uuid primary key references auth.users(id) on delete cascade,
  admin boolean not null default false,
  created_at timestamptz not null default now()
);
create table public.jod_signup_codes(code text primary key, expires timestamptz not null);
alter table public.jod_members enable row level security;
alter table public.jod_signup_codes enable row level security;
revoke all on public.jod_members, public.jod_signup_codes from anon, authenticated;
create policy "no direct access" on public.jod_members for select to authenticated using (false);
create policy "no direct access" on public.jod_signup_codes for select to authenticated using (false);
-- คนที่ใช้อยู่แล้วเป็นผู้ดูแลทั้งหมด
insert into public.jod_members(id, admin) select id, true from public.jod_profiles union select owner, true from public.jod_records;
-- ไม่ใช่สมาชิก เก็บข้อมูลใน JOD ไม่ได้ ไม่ว่าจะเรียกฟังก์ชันไหน
alter table public.jod_profiles add constraint jod_profiles_member foreign key (id) references public.jod_members(id) on delete cascade;
alter table public.jod_records add constraint jod_records_member foreign key (owner) references public.jod_members(id) on delete cascade;

-- เช็กสิทธิ์ หรือใช้รหัสสมัคร: ok, need (ยังไม่มีรหัส), bad (รหัสผิด), full (ครบ 5 คน) ระบบเปล่า คนแรกเป็นผู้ดูแล
create function public.jod_enter(join_code text default null) returns text
language plpgsql security definer set search_path = '' as $$
declare u uuid := auth.uid(); n int; c text;
begin
  if u is null then raise exception 'not signed in' using errcode = '42501'; end if;
  if exists (select 1 from public.jod_members where id = u) then return 'ok'; end if;
  perform pg_advisory_xact_lock(hashtextextended('jod_members', 0));
  select count(*) into n from public.jod_members;
  if n = 0 then insert into public.jod_members(id, admin) values (u, true) on conflict do nothing; return 'ok'; end if;
  if join_code is null then return 'need'; end if;
  select code into c from public.jod_signup_codes where code = upper(btrim(join_code)) and expires > now();
  if c is null then return 'bad'; end if;
  if n >= 5 then return 'full'; end if;
  delete from public.jod_signup_codes where code = c;
  insert into public.jod_members(id) values (u) on conflict do nothing;
  return 'ok';
end $$;

-- ผู้ดูแล: ดูจำนวนผู้ใช้และรหัสที่ยังใช้ได้ หรือออกรหัสใหม่ (มีได้ครั้งละ 1 รหัส) คนอื่นได้ null
create function public.jod_signup_code(make boolean default false) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare n int; c text := ''; i int;
  a constant text := 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'; b bytea := decode(replace(gen_random_uuid()::text, '-', ''), 'hex');
begin
  if not exists (select 1 from public.jod_members where id = auth.uid() and admin) then return null; end if;
  perform pg_advisory_xact_lock(hashtextextended('jod_members', 0));
  select count(*) into n from public.jod_members;
  if make then
    if n >= 5 then raise exception 'users full' using errcode = 'P0001'; end if;
    foreach i in array array[0,1,2,3,4,5,9,10] loop c := c || substr(a, get_byte(b, i) % 32 + 1, 1); end loop;
    delete from public.jod_signup_codes where true;
    insert into public.jod_signup_codes values (c, now() + interval '7 days');
  end if;
  return jsonb_build_object('n', n, 'max', 5, 'code', (select code from public.jod_signup_codes where expires > now() limit 1));
end $$;
revoke execute on function public.jod_enter(text), public.jod_signup_code(boolean) from public, anon;
grant execute on function public.jod_enter(text), public.jod_signup_code(boolean) to authenticated;

-- จำกัดพื้นที่ต่อบัญชี 20 MB (ราว 60,000 รายการขึ้นไป) กันบัญชีเดียวทำฐานข้อมูลเต็ม
create or replace function public.jod_push(items jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare u uuid := auth.uid(); it jsonb; d jsonb; k text; kd text; del boolean; sh boolean; day date; amt numeric; bad jsonb := '[]';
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
      k := it->>'key'; kd := split_part(k, ':', 1); d := it->'data'; del := coalesce((it->>'deleted')::boolean, false);
      sh := false; day := null; amt := null;
      if kd not in ('e','cat','icat','acc','plan','rec','prefs','inc','order','ast','debt','nw') or char_length(k) > 80 then raise exception 'bad key'; end if;
      if del then d := null;
      else
        if jsonb_typeof(d) is distinct from 'object' or pg_column_size(d) > 8000 then raise exception 'bad data'; end if;
        if kd = 'e' then
          day := (d->>'d')::date; amt := (d->>'amt')::numeric;
          if day is null or amt is null or amt <= 0 or amt > 1e11 or coalesce(d->>'t','') not in ('x','i','t') then raise exception 'bad entry'; end if;
          sh := coalesce(d->>'home','0') = '1' or coalesce(d->>'acct','') = 'pot' or coalesce(d->>'to','') = 'pot' or coalesce(d->>'cat','') = 'pool';
        end if;
      end if;
      insert into public.jod_records as r (owner, key, kind, data, ts, rev, deleted, shared, ever_shared, spent_on, amount)
      values (u, k, kd, d, least((it->>'ts')::bigint, lim), nextval('public.jod_rev'), del, sh, sh, day, amt)
      on conflict (owner, key) do update set data = excluded.data, ts = excluded.ts, rev = excluded.rev, deleted = excluded.deleted,
        shared = excluded.shared, ever_shared = r.ever_shared or excluded.shared, spent_on = excluded.spent_on, amount = excluded.amount
      where excluded.ts >= r.ts;
    exception when others then bad := bad || jsonb_build_array(it->>'key');
    end;
  end loop;
  return jsonb_build_object('rejected', bad);
end $$;
