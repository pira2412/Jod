-- รับข้อมูลทรัพย์สิน (ast) หนี้สิน (debt) และ Net Worth รายเดือน (nw)
create or replace function public.jod_push(items jsonb) returns jsonb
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
