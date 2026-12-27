\set ON_ERROR_STOP 1
insert into auth.users(id,email) values('00000000-0000-0000-0000-00000000000a','a'),('00000000-0000-0000-0000-00000000000b','b'),('00000000-0000-0000-0000-00000000000c','c');
set role authenticated;
set request.uid='00000000-0000-0000-0000-00000000000a';
select jod_push('[{"key":"e:1","ts":5,"data":{"t":"x","d":"2026-12-27","amt":65,"name":"secret","acct":"kb"}},{"key":"e:2","ts":5,"data":{"t":"x","d":"2026-12-27","amt":100,"home":1,"name":"soap","acct":"kb","note":"hush"}},{"key":"e:3","ts":5,"data":{"t":"x","d":"2026-12-27","amt":-1}},{"key":"zz:1","ts":1,"data":{}}]') r \gset
select :'r'::jsonb->'rejected'='["e:3","zz:1"]' ok \gset
\if :ok \else \echo FAIL reject
\endif
select jod_push('[{"key":"e:1","ts":4,"data":{"t":"x","d":"2026-12-27","amt":999}}]');
select data->>'amt'='65' ok from jod_records where key='e:1' \gset
\if :ok \else \echo FAIL lww
\endif
select jod_household_code() code \gset
set request.uid='00000000-0000-0000-0000-00000000000b';
select count(*)=0 ok from jod_records \gset
\if :ok \else \echo FAIL rls
\endif
select jod_household_join('WRONGXXX')=false and jod_household_join(lower(:'code')) ok \gset
\if :ok \else \echo FAIL join
\endif
select jod_pull(0) p \gset
select jsonb_array_length(:'p'::jsonb->'partner')=1 and :'p' not like '%secret%' and :'p' not like '%hush%' and :'p' not like '%"kb"%' ok \gset
\if :ok \else \echo FAIL partner privacy
\endif
-- เปลี่ยนเป็นส่วนตัวแล้ว อีกคนต้องไม่เห็นอีก
set request.uid='00000000-0000-0000-0000-00000000000a';
select jod_push('[{"key":"e:2","ts":6,"data":{"t":"x","d":"2026-12-27","amt":100,"name":"soap2","acct":"kb"}}]');
set request.uid='00000000-0000-0000-0000-00000000000b';
select (jod_pull(0)->'partner'->0->>'deleted')::bool and jod_pull(0)::text not like '%soap2%' ok \gset
\if :ok \else \echo FAIL unshare
\endif
set request.uid='00000000-0000-0000-0000-00000000000c';
select jod_household_join(:'code')=false and jod_pull(0)->'partner'='[]' ok \gset
\if :ok \else \echo FAIL third person
\endif
\set ON_ERROR_STOP 0
\echo expect 4 permission errors:
insert into jod_records(owner,key,kind,ts,rev) values('00000000-0000-0000-0000-00000000000c','x','e',1,1);
select * from jod_households;
reset role; set role anon;
select jod_pull(0);
select * from jod_records;
