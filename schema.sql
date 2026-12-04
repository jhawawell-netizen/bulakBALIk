-- bulakBALIk database schema (Supabase PostgreSQL)
create extension if not exists pgcrypto;
create table if not exists public.cases (
 id uuid primary key default gen_random_uuid(),
 title text not null,
 region text not null check(region in ('Denpasar','Badung','Gianyar','Tabanan','Bangli','Klungkung','Karangasem','Buleleng','Jembrana')),
 category text not null,
 classification text,
 case_status text not null default 'penelusuran' check(case_status in ('penelusuran','penyelidikan','penyidikan','penuntutan','putusan','inkracht','ditutup')),
 verification_status text not null default 'belum_terverifikasi' check(verification_status in ('belum_terverifikasi','terverifikasi')),
 summary text,
 event_date date,
 created_at timestamptz not null default now(),
 updated_at timestamptz not null default now()
);
create table if not exists public.sources (
 id uuid primary key default gen_random_uuid(),
 case_id uuid not null references public.cases(id) on delete cascade,
 title text not null,
 publisher text not null,
 url text not null,
 published_at date,
 accessed_at date not null default current_date,
 source_type text not null default 'media',
 created_at timestamptz not null default now(),
 unique(case_id,url)
);
create table if not exists public.assets (
 id uuid primary key default gen_random_uuid(),
 title text not null,
 region text not null check(region in ('Denpasar','Badung','Gianyar','Tabanan','Bangli','Klungkung','Karangasem','Buleleng','Jembrana')),
 asset_type text not null,
 finding_status text not null default 'perlu_verifikasi' check(finding_status in ('perlu_verifikasi','dokumen_diperiksa','dikonfirmasi_otoritas','putusan')),
 public_summary text,
 source_url text not null,
 created_at timestamptz not null default now()
);
alter table public.cases enable row level security;
alter table public.sources enable row level security;
alter table public.assets enable row level security;
revoke all on public.cases,public.sources,public.assets from anon,authenticated;
grant select on public.cases,public.sources,public.assets to anon,authenticated;
drop policy if exists "public read cases" on public.cases;
create policy "public read cases" on public.cases for select to anon,authenticated using(true);
drop policy if exists "public read sources" on public.sources;
create policy "public read sources" on public.sources for select to anon,authenticated using(true);
drop policy if exists "public read assets" on public.assets;
create policy "public read assets" on public.assets for select to anon,authenticated using(true);
-- Tidak ada izin tulis publik. Entri data dilakukan melalui akses admin tepercaya.
