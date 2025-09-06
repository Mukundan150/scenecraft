-- =========================================
-- CINI STORYBOARD GENERATOR DATABASE SCHEMA
-- =========================================

-- Enable Row Level Security
-- This ensures users can only access their own data

-- =========================================
-- 1. PROJECTS TABLE
-- =========================================

CREATE TABLE public.projects (
  id uuid DEFAULT gen_random_uuid() PRIMARY KEY,
  user_id uuid REFERENCES auth.users(id) ON DELETE CASCADE NOT NULL,
  title varchar(255) NOT NULL,
  description text,
  script text,
  created_at timestamp with time zone DEFAULT timezone('utc'::text, now()) NOT NULL,
  updated_at timestamp with time zone DEFAULT timezone('utc'::text, now()) NOT NULL
);

-- Enable RLS on projects table
ALTER TABLE public.projects ENABLE ROW LEVEL SECURITY;

-- Policy: Users can only see their own projects
CREATE POLICY "Users can view their own projects" ON public.projects
  FOR SELECT USING (auth.uid() = user_id);

-- Policy: Users can insert their own projects
CREATE POLICY "Users can insert their own projects" ON public.projects
  FOR INSERT WITH CHECK (auth.uid() = user_id);

-- Policy: Users can update their own projects
CREATE POLICY "Users can update their own projects" ON public.projects
  FOR UPDATE USING (auth.uid() = user_id);

-- Policy: Users can delete their own projects
CREATE POLICY "Users can delete their own projects" ON public.projects
  FOR DELETE USING (auth.uid() = user_id);

-- =========================================
-- 2. STORYBOARDS TABLE
-- =========================================

CREATE TABLE public.storyboards (
  id uuid DEFAULT gen_random_uuid() PRIMARY KEY,
  project_id uuid REFERENCES public.projects(id) ON DELETE CASCADE NOT NULL,
  user_id uuid REFERENCES auth.users(id) ON DELETE CASCADE NOT NULL,
  scenes jsonb NOT NULL DEFAULT '[]'::jsonb,
  metadata jsonb DEFAULT '{}'::jsonb, -- For storing additional info like generation settings
  created_at timestamp with time zone DEFAULT timezone('utc'::text, now()) NOT NULL,
  updated_at timestamp with time zone DEFAULT timezone('utc'::text, now()) NOT NULL
);

-- Enable RLS on storyboards table
ALTER TABLE public.storyboards ENABLE ROW LEVEL SECURITY;

-- Policy: Users can only see their own storyboards
CREATE POLICY "Users can view their own storyboards" ON public.storyboards
  FOR SELECT USING (auth.uid() = user_id);

-- Policy: Users can insert their own storyboards
CREATE POLICY "Users can insert their own storyboards" ON public.storyboards
  FOR INSERT WITH CHECK (auth.uid() = user_id);

-- Policy: Users can update their own storyboards
CREATE POLICY "Users can update their own storyboards" ON public.storyboards
  FOR UPDATE USING (auth.uid() = user_id);

-- Policy: Users can delete their own storyboards
CREATE POLICY "Users can delete their own storyboards" ON public.storyboards
  FOR DELETE USING (auth.uid() = user_id);

-- =========================================
-- 3. SCENES TABLE (Alternative normalized approach)
-- =========================================

CREATE TABLE public.scenes (
  id uuid DEFAULT gen_random_uuid() PRIMARY KEY,
  storyboard_id uuid REFERENCES public.storyboards(id) ON DELETE CASCADE NOT NULL,
  user_id uuid REFERENCES auth.users(id) ON DELETE CASCADE NOT NULL,
  scene_number integer NOT NULL,
  scene_text text NOT NULL,
  image_url varchar(500), -- For storing image URLs (if using Supabase Storage)
  image_data text, -- For base64 encoded images (current approach)
  ai_prompt text, -- The prompt used to generate the image
  generation_metadata jsonb DEFAULT '{}'::jsonb, -- AI generation details
  created_at timestamp with time zone DEFAULT timezone('utc'::text, now()) NOT NULL,
  updated_at timestamp with time zone DEFAULT timezone('utc'::text, now()) NOT NULL,
  
  -- Ensure scene numbers are unique per storyboard
  UNIQUE(storyboard_id, scene_number)
);

-- Enable RLS on scenes table
ALTER TABLE public.scenes ENABLE ROW LEVEL SECURITY;

-- Policy: Users can only see their own scenes
CREATE POLICY "Users can view their own scenes" ON public.scenes
  FOR SELECT USING (auth.uid() = user_id);

-- Policy: Users can insert their own scenes
CREATE POLICY "Users can insert their own scenes" ON public.scenes
  FOR INSERT WITH CHECK (auth.uid() = user_id);

-- Policy: Users can update their own scenes
CREATE POLICY "Users can update their own scenes" ON public.scenes
  FOR UPDATE USING (auth.uid() = user_id);

-- Policy: Users can delete their own scenes
CREATE POLICY "Users can delete their own scenes" ON public.scenes
  FOR DELETE USING (auth.uid() = user_id);

-- =========================================
-- 4. INDEXES FOR PERFORMANCE
-- =========================================

-- Index for faster project queries by user
CREATE INDEX idx_projects_user_id ON public.projects(user_id);
CREATE INDEX idx_projects_created_at ON public.projects(created_at DESC);

-- Index for faster storyboard queries
CREATE INDEX idx_storyboards_project_id ON public.storyboards(project_id);
CREATE INDEX idx_storyboards_user_id ON public.storyboards(user_id);

-- Index for faster scene queries
CREATE INDEX idx_scenes_storyboard_id ON public.scenes(storyboard_id);
CREATE INDEX idx_scenes_user_id ON public.scenes(user_id);
CREATE INDEX idx_scenes_scene_number ON public.scenes(storyboard_id, scene_number);

-- =========================================
-- 5. FUNCTIONS AND TRIGGERS
-- =========================================

-- Function to automatically update updated_at timestamp
CREATE OR REPLACE FUNCTION public.handle_updated_at()
RETURNS trigger AS $$
BEGIN
  NEW.updated_at = timezone('utc'::text, now());
  RETURN NEW;
END;
$$ language plpgsql;

-- Triggers for updated_at
CREATE TRIGGER handle_updated_at_projects
  BEFORE UPDATE ON public.projects
  FOR EACH ROW EXECUTE FUNCTION public.handle_updated_at();

CREATE TRIGGER handle_updated_at_storyboards
  BEFORE UPDATE ON public.storyboards
  FOR EACH ROW EXECUTE FUNCTION public.handle_updated_at();

CREATE TRIGGER handle_updated_at_scenes
  BEFORE UPDATE ON public.scenes
  FOR EACH ROW EXECUTE FUNCTION public.handle_updated_at();

-- =========================================
-- 6. SAMPLE DATA STRUCTURE (JSONB Examples)
-- =========================================

/*
-- Example scenes JSONB structure in storyboards table:
{
  "scenes": [
    {
      "id": "uuid",
      "scene_number": 1,
      "text": "A boy walks in the park",
      "image": "base64_encoded_data",
      "ai_prompt": "A young boy walking through a sunny park",
      "created_at": "2025-01-01T00:00:00Z"
    },
    {
      "id": "uuid", 
      "scene_number": 2,
      "text": "He meets a friend",
      "image": "base64_encoded_data",
      "ai_prompt": "Two children meeting and greeting in a park",
      "created_at": "2025-01-01T00:00:00Z"
    }
  ]
}

-- Example metadata JSONB structure:
{
  "ai_model": "stable-diffusion-xl",
  "style": "cartoon",
  "aspect_ratio": "16:9",
  "generation_time": 12.5,
  "total_scenes": 5
}
*/

-- =========================================
-- 7. STORAGE BUCKET (Optional - for image files)
-- =========================================

-- If you want to store images as files instead of base64:
-- INSERT INTO storage.buckets (id, name, public) VALUES ('storyboard-images', 'storyboard-images', true);

-- =========================================
-- SETUP COMPLETE
-- =========================================

-- To apply this schema:
-- 1. Go to Supabase Dashboard → SQL Editor
-- 2. Copy and paste this entire schema
-- 3. Click "Run" to execute
-- 4. Verify tables are created in Table Editor
