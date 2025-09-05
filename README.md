# 🎬 Cini Storyboard Generator

A powerful AI-powered storyboard generation application that transforms scripts into visual storyboards using cutting-edge AI image generation technology.

![Storyboard Generator](https://img.shields.io/badge/AI-Powered-blue?style=for-the-badge&logo=artificial-intelligence)
![React](https://img.shields.io/badge/React-18+-61DAFB?style=for-the-badge&logo=react)
![Flask](https://img.shields.io/badge/Flask-2.3+-000000?style=for-the-badge&logo=flask)
![Supabase](https://img.shields.io/badge/Supabase-Database-3ECF8E?style=for-the-badge&logo=supabase)
![HuggingFace](https://img.shields.io/badge/🤗%20Hugging%20Face-AI-FFD21E?style=for-the-badge)

## ✨ Features

### 🤖 **AI-Powered Image Generation**
- **Multiple AI Providers**: Hugging Face SDXL-Lightning, OpenAI DALL-E, Stability AI, Replicate
- **Professional Quality**: Generate cinema-quality storyboard illustrations
- **Smart Fallbacks**: Automatic fallback to alternative providers or placeholders
- **Fast Processing**: 10-30 seconds per scene generation

### 📊 **Complete Project Management**
- **User Authentication**: Secure login/signup with Supabase Auth
- **Project CRUD**: Create, edit, delete, and organize projects
- **Persistent Storage**: All storyboards saved permanently in database
- **Multiple Storyboards**: Generate multiple versions per project

### 🎨 **Export & Sharing**
- **PDF Export**: High-quality PDF storyboard documents
- **PowerPoint Export**: Professional presentation slides
- **Shareable Links**: Direct URLs to view storyboards
- **Cross-Session Persistence**: Access your work from anywhere

### 🎯 **User Experience**
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Dark Theme**: Professional dark UI design
- **Real-time Progress**: Visual feedback during generation
- **Error Handling**: Graceful error recovery and user feedback

## 🚀 Quick Start

### Prerequisites

- **Node.js** (v16 or higher)
- **Python** (v3.8 or higher)
- **npm** or **yarn**
- **Git**

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/cini-storyboard-generator.git
   cd cini-storyboard-generator
   ```

2. **Install Frontend Dependencies**
   ```bash
   npm install
   ```

3. **Install Backend Dependencies**
   ```bash
   cd backend
   pip install flask flask-cors pillow reportlab python-pptx openai requests python-dotenv huggingface-hub
   ```

4. **Environment Setup**
   
   Create a `.env` file in the root directory:
   ```env
   # Supabase Configuration
   VITE_SUPABASE_URL=your_supabase_url
   VITE_SUPABASE_ANON_KEY=your_supabase_anon_key
   VITE_SUPABASE_SERVICE_ROLE_KEY=your_service_role_key
   SUPABASE_DB_PASSWORD=your_db_password
   SUPABASE_JWT_SECRET=your_jwt_secret
   
   # AI API Keys
   HF_TOKEN=your_huggingface_token
   OPENAI_API_KEY=your_openai_key
   STABILITY_API_KEY=your_stability_key
   REPLICATE_API_TOKEN=your_replicate_token
   ```

5. **Database Setup**
   
   Execute the database schema in your Supabase dashboard:
   ```sql
   -- Run the SQL commands from database/schema.sql
   ```

6. **Start the Application**
   
   **Backend** (Terminal 1):
   ```bash
   cd backend
   python app.py
   ```
   
   **Frontend** (Terminal 2):
   ```bash
   npm run dev
   ```

7. **Access the Application**
   - **Frontend**: http://localhost:5173
   - **Backend API**: http://localhost:5000

## 🏗️ Tech Stack

### Frontend
- **React 18** - Modern UI library
- **React Router** - Client-side routing
- **Vite** - Fast build tool and dev server
- **CSS3** - Custom responsive styling

### Backend
- **Flask** - Python web framework
- **Flask-CORS** - Cross-origin resource sharing
- **Python 3.8+** - Core programming language

### Database & Auth
- **Supabase** - Backend-as-a-Service
- **PostgreSQL** - Relational database
- **JWT Authentication** - Secure user sessions

### AI & ML
- **Hugging Face Hub** - AI model inference
- **SDXL-Lightning** - Fast image generation model
- **OpenAI DALL-E** - Premium image generation
- **Stability AI** - High-quality AI images
- **Replicate** - Multi-model AI platform

### File Processing
- **ReportLab** - PDF generation
- **python-pptx** - PowerPoint creation
- **Pillow (PIL)** - Image processing

## 📖 Usage Guide

### 1. **Create Account**
- Sign up with email/password
- Secure authentication via Supabase

### 2. **Create Project**
- Click "Create New Project"
- Enter project title and description

### 3. **Write Script**
- Enter your script with scenes separated by new lines
- Example:
  ```
  A brave knight stands on a mountain peak
  The knight draws a magical glowing sword
  A fierce dragon emerges from the clouds
  Epic battle begins with fire and steel
  ```

### 4. **Select AI Provider**
- Choose from multiple AI providers
- Hugging Face (Recommended) for free usage
- OpenAI DALL-E for premium quality

### 5. **Generate Storyboard**
- Click "Generate Storyboard"
- Watch AI create professional illustrations
- Images are automatically saved to database

### 6. **Export & Share**
- Export as PDF or PowerPoint
- Share direct links to storyboards
- Access from any device, anytime

## 🎯 Project Structure

```
cini-storyboard-generator/
├── public/                 # Static assets
├── src/
│   ├── components/         # React components
│   │   ├── Auth.jsx       # Authentication
│   │   ├── Dashboard.jsx  # Project management
│   │   ├── CreateProject.jsx
│   │   ├── ScriptInput.jsx
│   │   ├── StoryboardViewer.jsx
│   │   └── ...
│   ├── services/          # API integration
│   │   └── database.js    # Supabase client
│   └── assets/            # Images and icons
├── backend/
│   ├── app.py            # Flask API server
│   └── requirements.txt  # Python dependencies
├── database/
│   └── schema.sql        # Database structure
├── .env                  # Environment variables
└── package.json          # Node.js dependencies
```

## 🔧 API Documentation

### Core Endpoints

#### **POST** `/generate_storyboard`
Generate AI storyboard from script
```json
{
  "script": "Scene descriptions separated by newlines",
  "ai_provider": "huggingface"
}
```

#### **GET** `/export_pdf?storyboard_id={id}`
Download storyboard as PDF

#### **GET** `/export_pptx?storyboard_id={id}`
Download storyboard as PowerPoint

#### **GET** `/storyboard/{id}`
Retrieve storyboard by ID

## 🔐 Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `VITE_SUPABASE_URL` | Supabase project URL | ✅ |
| `VITE_SUPABASE_ANON_KEY` | Supabase anonymous key | ✅ |
| `HF_TOKEN` | Hugging Face API token | ✅ |
| `OPENAI_API_KEY` | OpenAI API key | ⚪ |
| `STABILITY_API_KEY` | Stability AI key | ⚪ |

## 🚀 Deployment

### Option 1: Vercel + Railway
- **Frontend**: Deploy to Vercel
- **Backend**: Deploy to Railway
- **Database**: Supabase (already cloud-hosted)

### Option 2: Docker
```dockerfile
# Build with Docker
docker build -t cini-storyboard .
docker run -p 3000:3000 -p 5000:5000 cini-storyboard
```

### Option 3: Traditional Hosting
- **Frontend**: Build with `npm run build`
- **Backend**: Deploy Flask app to your server
- **Environment**: Set production environment variables

## 🤝 Contributing

1. **Fork the repository**
2. **Create feature branch**: `git checkout -b feature/AmazingFeature`
3. **Commit changes**: `git commit -m 'Add AmazingFeature'`
4. **Push to branch**: `git push origin feature/AmazingFeature`
5. **Open Pull Request**

### Development Guidelines
- Follow React best practices
- Write clean, documented code
- Test AI integrations thoroughly
- Ensure mobile responsiveness

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Hugging Face** for providing excellent AI models
- **Supabase** for seamless backend services
- **React Team** for the amazing framework
- **OpenAI** for DALL-E integration
- **Stability AI** for Stable Diffusion models

## 🐛 Issues & Support

- **Bug Reports**: [GitHub Issues](https://github.com/yourusername/cini-storyboard-generator/issues)
- **Feature Requests**: [GitHub Discussions](https://github.com/yourusername/cini-storyboard-generator/discussions)
- **Documentation**: [Wiki](https://github.com/yourusername/cini-storyboard-generator/wiki)

## 📊 Features Roadmap

- [ ] **Video Storyboards** - Generate video previews
- [ ] **Collaborative Editing** - Team storyboard creation
- [ ] **Template Library** - Pre-built storyboard templates
- [ ] **Advanced AI Controls** - Style customization
- [ ] **Mobile App** - React Native version
- [ ] **API Marketplace** - Public API for developers

---

**Built with ❤️ for creators, filmmakers, and storytellers worldwide**

[![GitHub stars](https://img.shields.io/github/stars/yourusername/cini-storyboard-generator?style=social)](https://github.com/yourusername/cini-storyboard-generator/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/yourusername/cini-storyboard-generator?style=social)](https://github.com/yourusername/cini-storyboard-generator/network/members)
[![GitHub issues](https://img.shields.io/github/issues/yourusername/cini-storyboard-generator)](https://github.com/yourusername/cini-storyboard-generator/issues)
