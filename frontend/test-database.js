// Test script to check if Supabase tables exist
import { supabase } from './src/supabaseClient.js';

async function testDatabaseTables() {
  console.log('Testing Supabase database tables...');
  
  try {
    // Test if projects table exists
    const { data: projects, error: projectsError } = await supabase
      .from('projects')
      .select('count', { count: 'exact' });
    
    if (projectsError) {
      console.error('❌ Projects table does not exist or has issues:', projectsError.message);
    } else {
      console.log('✅ Projects table exists');
    }

    // Test if storyboards table exists
    const { data: storyboards, error: storyboardsError } = await supabase
      .from('storyboards')
      .select('count', { count: 'exact' });
    
    if (storyboardsError) {
      console.error('❌ Storyboards table does not exist or has issues:', storyboardsError.message);
    } else {
      console.log('✅ Storyboards table exists');
    }

    // Test if scenes table exists
    const { data: scenes, error: scenesError } = await supabase
      .from('scenes')
      .select('count', { count: 'exact' });
    
    if (scenesError) {
      console.error('❌ Scenes table does not exist or has issues:', scenesError.message);
    } else {
      console.log('✅ Scenes table exists');
    }

    // Test authentication
    const { data: { user } } = await supabase.auth.getUser();
    if (user) {
      console.log('✅ User is authenticated:', user.email);
    } else {
      console.log('ℹ️ No user currently authenticated');
    }

  } catch (error) {
    console.error('❌ Database connection error:', error);
  }
}

// Run the test
testDatabaseTables();
