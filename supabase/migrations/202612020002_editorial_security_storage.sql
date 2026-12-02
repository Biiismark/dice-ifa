create or replace function public.has_editor_role()
returns boolean language sql stable security definer set search_path = public
as $$ select exists(select 1 from public.user_roles where user_id=auth.uid() and role in ('admin','editor','reviewer')) $$;
create or replace function public.has_admin_role()
returns boolean language sql stable security definer set search_path = public
as $$ select exists(select 1 from public.user_roles where user_id=auth.uid() and role='admin') $$;

create table if not exists public.editorial_audit (
 id uuid primary key default gen_random_uuid(),
 actor_id uuid references auth.users(id),
 table_name text not null,
 record_id uuid,
 action text not null,
 note text,
 created_at timestamptz not null default now()
);
alter table public.editorial_audit enable row level security;
create policy "staff read editorial audit" on public.editorial_audit for select to authenticated using(public.has_editor_role());
create policy "staff insert editorial audit" on public.editorial_audit for insert to authenticated with check(public.has_editor_role() and actor_id=auth.uid());
create policy "staff manage sources" on public.sources for all to authenticated using(public.has_editor_role()) with check(public.has_editor_role());
create policy "staff manage source refs" on public.source_references for all to authenticated using(public.has_editor_role()) with check(public.has_editor_role());
create policy "staff manage odus" on public.odus for all to authenticated using(public.has_editor_role()) with check(public.has_editor_role());
create policy "staff manage aliases" on public.odu_aliases for all to authenticated using(public.has_editor_role()) with check(public.has_editor_role());
create policy "staff manage sections" on public.odu_sections for all to authenticated using(public.has_editor_role()) with check(public.has_editor_role());
create policy "staff manage itans" on public.itans for all to authenticated using(public.has_editor_role()) with check(public.has_editor_role());
create policy "staff manage itan links" on public.odu_itans for all to authenticated using(public.has_editor_role()) with check(public.has_editor_role());
create policy "staff manage media" on public.media_assets for all to authenticated using(public.has_editor_role()) with check(public.has_editor_role());
create policy "staff manage videos" on public.video_resources for all to authenticated using(public.has_editor_role()) with check(public.has_editor_role());
create policy "admin manage roles" on public.user_roles for all to authenticated using(public.has_admin_role()) with check(public.has_admin_role());
insert into storage.buckets(id,name,public,file_size_limit,allowed_mime_types)
values ('odu-art','odu-art',true,10485760,array['image/png','image/jpeg','image/webp','image/svg+xml']),
('media-thumbnails','media-thumbnails',true,10485760,array['image/png','image/jpeg','image/webp']),
('private-editorial','private-editorial',false,26214400,array['application/pdf','text/plain','application/json','audio/mpeg','audio/wav'])
on conflict(id) do nothing;
create policy "public read published visual assets" on storage.objects for select to anon,authenticated using(bucket_id in ('odu-art','media-thumbnails'));
create policy "staff upload visual assets" on storage.objects for insert to authenticated with check(bucket_id in ('odu-art','media-thumbnails','private-editorial') and public.has_editor_role());
create policy "staff update visual assets" on storage.objects for update to authenticated using(public.has_editor_role()) with check(public.has_editor_role());
create policy "staff delete visual assets" on storage.objects for delete to authenticated using(public.has_admin_role());
create or replace function public.touch_updated_at()
returns trigger language plpgsql as $$ begin new.updated_at=now(); return new; end $$;
alter table public.odus add column if not exists updated_at timestamptz not null default now();
alter table public.sources add column if not exists updated_at timestamptz not null default now();
alter table public.itans add column if not exists updated_at timestamptz not null default now();
drop trigger if exists touch_odus_updated_at on public.odus;
create trigger touch_odus_updated_at before update on public.odus for each row execute function public.touch_updated_at();
drop trigger if exists touch_sources_updated_at on public.sources;
create trigger touch_sources_updated_at before update on public.sources for each row execute function public.touch_updated_at();
drop trigger if exists touch_itans_updated_at on public.itans;
create trigger touch_itans_updated_at before update on public.itans for each row execute function public.touch_updated_at();
create index if not exists source_refs_source_page on public.source_references(source_id,printed_page);
create index if not exists sections_odu_order on public.odu_sections(odu_id,sort_order);
create index if not exists videos_odu_status on public.video_resources(odu_id,review_status);
create index if not exists aliases_normalized_lower on public.odu_aliases(lower(normalized_alias));
