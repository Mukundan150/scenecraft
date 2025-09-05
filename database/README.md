# Database Setup Instructions

## 1. Get Required Credentials from Supabase

Go to your Supabase project dashboard: https://supabase.com/dashboard/project/ifrqbxhrfxbgjywpgnkq

### Get Service Role Key:
1. Go to **Settings** → **API**
2. Copy the **service_role** key (NOT the anon key)
3. Add it to `.env` file as `VITE_SUPABASE_SERVICE_ROLE_KEY`

### Get Database Password:
1. Go to **Settings** → **Database**
2. Copy the database password or reset it
3. Add it to `.env` file as `SUPABASE_DB_PASSWORD`

### Get JWT Secret:
1. Go to **Settings** → **API**
2. Copy the **JWT Secret**
3. Add it to `.env` file as `SUPABASE_JWT_SECRET`

## 2. Create Database Tables

1. Go to **SQL Editor** in your Supabase dashboard
2. Open the file `database/schema.sql` from this project
3. Copy the entire SQL content
4. Paste it into the SQL Editor
5. Click **"Run"** to execute the schema

## 3. Verify Tables Creation

Go to **Table Editor** and verify these tables exist:
- ✅ `projects`
- ✅ `storyboards` 
- ✅ `scenes`

## 4. Test Row Level Security

The schema includes Row Level Security (RLS) policies that ensure:
- Users can only see their own projects
- Users can only modify their own data
- All operations are automatically filtered by user_id

## 5. Environment Variables Template

Your `.env` file should look like this:

```env
# Supabase Configuration
VITE_SUPABASE_URL=https://ifrqbxhrfxbgjywpgnkq.supabase.co
VITE_SUPABASE_ANON_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImlmcnFieGhyZnhiZ2p5d3BnbmtxIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTY3OTU0ODIsImV4cCI6MjA3MjM3MTQ4Mn0.TPlaW2PJ34UK_nrl9qeSsUl29FAvq3FG07D_4eecylU

# Add these from your Supabase dashboard:
VITE_SUPABASE_SERVICE_ROLE_KEY=your_service_role_key_here
SUPABASE_DB_PASSWORD=your_database_password_here
SUPABASE_JWT_SECRET=your_jwt_secret_here
```

## 6. Update Frontend Components

After setting up the database, update your React components to use the database service instead of localStorage:

- Update `Dashboard.jsx` to use `projectService.getProjects()`
- Update `CreateProject.jsx` to use `projectService.createProject()`
- Update `ScriptInput.jsx` to use `storyboardService.createStoryboard()`

## 7. Migration

The `migrationService.migrateLocalStorageProjects()` function can automatically migrate existing localStorage projects to the database.

## Next Steps

1. ✅ Add credentials to `.env`
2. ✅ Run the SQL schema in Supabase
3. ✅ Update frontend components to use database
4. ✅ Test the migration function
5. ✅ Remove localStorage fallbacks
