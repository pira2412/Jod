-- จำลองส่วนของ Supabase ที่ใช้ เพื่อทดสอบในเครื่อง
do $$begin create role anon nologin;exception when duplicate_object then null;end$$;
do $$begin create role authenticated nologin;exception when duplicate_object then null;end$$;
create schema auth; grant usage on schema auth to anon, authenticated;
create table auth.users(id uuid primary key default gen_random_uuid(), email text unique, pw text);
create function auth.uid() returns uuid language sql stable as $$select nullif(current_setting('request.uid',true),'')::uuid$$;
