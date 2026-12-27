-- JOD MVP: ทุกตารางขึ้นต้นด้วย jod_ ไม่ยุ่งกับของเดิมในโปรเจกต์
create sequence public.jod_rev;

create table public.jod_households(
  id uuid primary key default gen_random_uuid(),
  code text unique, code_expires timestamptz,
  pot_base numeric(14,2) not null default 0, pot_checked date,
  created_at timestamptz not null default now()
);
create table public.jod_profiles(
  id uuid primary key references auth.users(id) on delete cascade,
  name text not null default '' check (char_length(name) <= 40),
  household_id uuid references public.jod_households(id) on delete set null
);
create index jod_profiles_household on public.jod_profiles(household_id);
-- หนึ่งแถวต่อหนึ่งสิ่ง: e:=รายการ cat:/icat:=หมวด acc:=บัญชี plan:=งบ rec:=รายการประจำ prefs, inc, order
create table public.jod_records(
  owner uuid not null references auth.users(id) on delete cascade,
  key text not null check (char_length(key) <= 80),
  kind text not null,
  data jsonb,
  ts bigint not null,
  rev bigint not null,
  deleted boolean not null default false,
  shared boolean not null default false,
  ever_shared boolean not null default false,
  spent_on date,
  amount numeric(14,2),
  primary key (owner, key)
);
create index jod_records_rev on public.jod_records(owner, rev);
create index jod_records_shared on public.jod_records(owner, rev) where ever_shared;

alter table public.jod_households enable row level security;
alter table public.jod_profiles enable row level security;
alter table public.jod_records enable row level security;
revoke all on public.jod_households, public.jod_profiles, public.jod_records from anon, authenticated;
revoke all on sequence public.jod_rev from anon, authenticated;
grant select on public.jod_profiles, public.jod_records to authenticated;
create policy "own profile" on public.jod_profiles for select to authenticated using (id = (select auth.uid()));
create policy "own records" on public.jod_records for select to authenticated using (owner = (select auth.uid()));
create policy "no direct access" on public.jod_households for select to authenticated using (false);

-- เขียนได้ทางฟังก์ชันเท่านั้น และเขียนได้เฉพาะของตัวเอง
create function public.jod_push(items jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare u uuid := auth.uid(); it jsonb; d jsonb; k text; kd text; del boolean; sh boolean; day date; amt numeric; bad jsonb := '[]';
  lim bigint := (extract(epoch from now()) * 1000)::bigint + 60000; cnt int;
begin
  if u is null then raise exception 'not signed in' using errcode = '42501'; end if;
  if jsonb_typeof(items) is distinct from 'array' or jsonb_array_length(items) > 500 then raise exception 'bad batch' using errcode = '22023'; end if;
  perform pg_advisory_xact_lock(hashtextextended(u::text, 0));
  select count(*) into cnt from public.jod_records where owner = u;
  if cnt > 100000 then raise exception 'too many records' using errcode = '54000'; end if;
  for it in select value from jsonb_array_elements(items) loop
    begin
      k := it->>'key'; kd := split_part(k, ':', 1); d := it->'data'; del := coalesce((it->>'deleted')::boolean, false);
      sh := false; day := null; amt := null;
      if kd not in ('e','cat','icat','acc','plan','rec','prefs','inc','order') or char_length(k) > 80 then raise exception 'bad key'; end if;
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

-- since = ของฉัน, psince = ของอีกคน, pid = อีกคนที่เครื่องนี้รู้จักอยู่ (เปลี่ยนคนแล้วเริ่มอ่านใหม่)
create function public.jod_pull(since bigint, psince bigint default 0, pid uuid default null) returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare u uuid := auth.uid(); h public.jod_households; me public.jod_profiles; p public.jod_profiles; mine jsonb; theirs jsonb := '[]';
begin
  if u is null then raise exception 'not signed in' using errcode = '42501'; end if;
  select * into me from public.jod_profiles where id = u;
  if me.household_id is not null then
    select * into h from public.jod_households where id = me.household_id;
    select * into p from public.jod_profiles where household_id = me.household_id and id <> u limit 1;
  end if;
  select coalesce(jsonb_agg(jsonb_build_object('key', key, 'data', data, 'ts', ts, 'rev', rev, 'deleted', deleted) order by rev), '[]') into mine
    from (select * from public.jod_records where owner = u and rev > since order by rev limit 1000) q;
  if p.id is not null then
    if pid is distinct from p.id then psince := 0; end if;
    -- ไม่ส่งชื่อบัญชี โน้ต ป้ายกำกับ และแหล่งเงินของอีกคน
    select coalesce(jsonb_agg(jsonb_build_object('key', key, 'rev', rev, 'deleted', deleted or not shared, 'data',
        case when shared and not deleted then jsonb_strip_nulls(jsonb_build_object(
          't', data->'t', 'd', data->'d', 'name', data->'name', 'amt', data->'amt', 'cat', data->'cat', 'cn', data->'cn', 'ci', data->'ci', 'c', data->'c',
          'home', data->'home',
          'acct', case when data->>'acct' = 'pot' then 'pot' end, 'to', case when data->>'to' = 'pot' then 'pot' end)) end) order by rev), '[]') into theirs
      from (select * from public.jod_records where owner = p.id and ever_shared and rev > psince order by rev limit 1000) q;
  end if;
  return jsonb_build_object('name', me.name, 'mine', mine, 'partner', theirs, 'partner_id', p.id, 'partner_name', p.name,
    'household', case when h.id is null then null else jsonb_build_object('id', h.id, 'pot_base', h.pot_base, 'pot_checked', h.pot_checked,
      'code', case when h.code_expires > now() then h.code end) end);
end $$;

create function public.jod_set_name(new_name text) returns void
language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then raise exception 'not signed in' using errcode = '42501'; end if;
  insert into public.jod_profiles(id, name) values (auth.uid(), left(btrim(new_name), 40))
  on conflict (id) do update set name = excluded.name;
end $$;

-- สร้างกระเป๋าบ้าน หรือออกรหัสใหม่ถ้ามีอยู่แล้ว รหัสใช้ได้ครั้งเดียวใน 7 วัน
create function public.jod_household_code() returns text
language plpgsql security definer set search_path = '' as $$
declare u uuid := auth.uid(); h uuid; c text := '';
  a constant text := 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'; b bytea := decode(replace(gen_random_uuid()::text, '-', ''), 'hex'); i int;
begin
  if u is null then raise exception 'not signed in' using errcode = '42501'; end if;
  -- ข้ามไบต์ 6 และ 8 ของ uuid เพราะเป็นค่าคงที่บางส่วน
  foreach i in array array[0,1,2,3,4,5,9,10] loop c := c || substr(a, get_byte(b, i) % 32 + 1, 1); end loop;
  insert into public.jod_profiles(id) values (u) on conflict do nothing;
  select household_id into h from public.jod_profiles where id = u for update;
  if h is null then
    insert into public.jod_households(code, code_expires) values (c, now() + interval '7 days') returning id into h;
    update public.jod_profiles set household_id = h where id = u;
  elsif (select count(*) from public.jod_profiles where household_id = h) >= 2 then
    raise exception 'household full' using errcode = 'P0001';
  else update public.jod_households set code = c, code_expires = now() + interval '7 days' where id = h;
  end if;
  return c;
end $$;

create function public.jod_household_join(join_code text) returns boolean
language plpgsql security definer set search_path = '' as $$
declare u uuid := auth.uid(); h uuid; old uuid;
begin
  if u is null then raise exception 'not signed in' using errcode = '42501'; end if;
  select id into h from public.jod_households where code = upper(btrim(join_code)) and code_expires > now() for update;
  if h is null then return false; end if;
  insert into public.jod_profiles(id) values (u) on conflict do nothing;
  select household_id into old from public.jod_profiles where id = u for update;
  if old = h or (select count(*) from public.jod_profiles where household_id = h) >= 2 then return false; end if;
  if old is not null and (select count(*) from public.jod_profiles where household_id = old) > 1 then return false; end if;
  update public.jod_profiles set household_id = h where id = u;
  update public.jod_households set code = null, code_expires = null where id = h;
  if old is not null then delete from public.jod_households where id = old; end if;
  return true;
end $$;

create function public.jod_household_leave() returns void
language plpgsql security definer set search_path = '' as $$
declare u uuid := auth.uid(); h uuid;
begin
  if u is null then raise exception 'not signed in' using errcode = '42501'; end if;
  select household_id into h from public.jod_profiles where id = u for update;
  if h is null then return; end if;
  update public.jod_profiles set household_id = null where id = u;
  if not exists (select 1 from public.jod_profiles where household_id = h) then delete from public.jod_households where id = h; end if;
end $$;

create function public.jod_pot_set(base numeric, checked date) returns void
language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then raise exception 'not signed in' using errcode = '42501'; end if;
  update public.jod_households set pot_base = base, pot_checked = checked
  where id = (select household_id from public.jod_profiles where id = auth.uid());
end $$;

revoke execute on function public.jod_push(jsonb), public.jod_pull(bigint, bigint, uuid), public.jod_set_name(text), public.jod_household_code(),
  public.jod_household_join(text), public.jod_household_leave(), public.jod_pot_set(numeric, date) from public, anon;
grant execute on function public.jod_push(jsonb), public.jod_pull(bigint, bigint, uuid), public.jod_set_name(text), public.jod_household_code(),
  public.jod_household_join(text), public.jod_household_leave(), public.jod_pot_set(numeric, date) to authenticated;
