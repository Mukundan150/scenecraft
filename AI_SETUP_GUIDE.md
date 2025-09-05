# 🤖 AI Image Generation Setup Guide

## Overview
Your storyboard generator now supports **4 different AI image generation APIs**:

1. **OpenAI DALL-E 3** - Highest quality ($0.04/image)
2. **Stability AI** - Great quality ($0.02/image) 
3. **Hugging Face** - Free tier available
4. **Replicate** - Good value ($0.01/image)

## 🚀 Quick Start

### 1. Choose Your AI Provider(s)
Pick based on your needs:
- **Best Quality**: OpenAI DALL-E
- **Best Value**: Replicate
- **Free Testing**: Hugging Face
- **Balanced**: Stability AI

### 2. Get API Keys

#### OpenAI DALL-E (Recommended for Quality)
```
1. Go to: https://platform.openai.com/api-keys
2. Sign up/Login
3. Create a new API key
4. Add $5+ credit to your account
5. Copy the key (starts with sk-...)
```

#### Stability AI
```
1. Go to: https://platform.stability.ai/account/keys
2. Sign up/Login
3. Create an API key
4. Add credits to your account
5. Copy the key
```

#### Hugging Face (Free Option)
```
1. Go to: https://huggingface.co/settings/tokens
2. Sign up/Login
3. Create a new token with "Inference" permission
4. Copy the token (starts with hf_...)
```

#### Replicate (Good Value)
```
1. Go to: https://replicate.com/account/api-tokens
2. Sign up/Login
3. Create an API token
4. Add payment method
5. Copy the token (starts with r8_...)
```

### 3. Update Your .env File
Add your API keys to the `.env` file:

```env
# AI Image Generation API Keys
OPENAI_API_KEY=sk-your_openai_key_here
STABILITY_API_KEY=your_stability_key_here
HUGGINGFACE_API_KEY=hf_your_huggingface_token_here
REPLICATE_API_TOKEN=r8_your_replicate_token_here
```

### 4. Test AI Generation

#### Method 1: Test API Endpoint
```bash
curl -X POST http://localhost:5000/test_ai \
  -H "Content-Type: application/json" \
  -d '{"prompt": "A cat sitting in a garden", "provider": "auto"}'
```

#### Method 2: Check Available Providers
```bash
curl http://localhost:5000/ai_providers
```

## 🎯 Usage in Your App

### Automatic Mode (Recommended)
When you generate a storyboard, it will automatically try providers in this order:
1. OpenAI (if available)
2. Stability AI (if available)
3. Hugging Face (if available)
4. Replicate (if available)
5. Placeholder (if all fail)

### Manual Provider Selection
You can specify which provider to use by sending this in your storyboard request:

```json
{
  "script": "Your script here...",
  "ai_provider": "openai"  // or "stability", "huggingface", "replicate"
}
```

## 🔧 Technical Details

### New API Endpoints

#### 1. Enhanced Storyboard Generation
```
POST /generate_storyboard
{
  "script": "Scene 1: A hero walks into a dark forest...",
  "ai_provider": "auto"  // optional: "openai", "stability", "huggingface", "replicate"
}
```

#### 2. Test AI Generation
```
POST /test_ai
{
  "prompt": "A beautiful sunset over mountains",
  "provider": "auto"  // optional: specific provider
}
```

#### 3. Check Provider Status
```
GET /ai_providers
```

### Cost Breakdown
| Provider | Cost per Image | Quality | Speed | Free Tier |
|----------|----------------|---------|-------|-----------|
| OpenAI DALL-E | ~$0.04 | Excellent | Fast | No |
| Stability AI | ~$0.02 | Very Good | Medium | No |
| Hugging Face | Free/Low | Good | Slower | Yes |
| Replicate | ~$0.01 | Good | Medium | No |

### Image Quality Features
- **Storyboard-optimized prompts**: Each prompt is enhanced for cinematic storyboard style
- **High resolution**: 1024x1024 images
- **Fallback system**: If AI fails, uses placeholder images
- **Error handling**: Graceful degradation with detailed error messages

## 🎨 Prompt Enhancement
Your prompts are automatically enhanced for better storyboard results:

**Original**: "A man walks down the street"
**Enhanced**: "Professional storyboard illustration: A man walks down the street. Cinematic style, professional storyboard sketch, black and white with selective color highlights."

## 🚨 Troubleshooting

### Common Issues

1. **"API key not found"**
   - Check your .env file has the correct key format
   - Restart your Flask server after adding keys

2. **"Failed to generate image"**
   - Check your API account has sufficient credits
   - Try a different provider
   - Check your internet connection

3. **"Model loading" (Hugging Face)**
   - Free tier models sometimes need to "warm up"
   - Wait 10-30 seconds and try again

4. **Slow generation**
   - Normal for free/cheap providers
   - OpenAI is fastest (~10-30 seconds)
   - Hugging Face can take 30-120 seconds

### Testing Commands

```bash
# Test with curl
curl -X POST http://localhost:5000/test_ai \
  -H "Content-Type: application/json" \
  -d '{"prompt": "test image", "provider": "huggingface"}'

# Check server logs
# Look for "Successfully generated image using [provider]" messages
```

## 🎯 Next Steps

1. **Get at least one API key** (Hugging Face is free to start)
2. **Test with a simple prompt** using the `/test_ai` endpoint
3. **Generate your first AI storyboard** 
4. **Monitor costs** and adjust provider preferences

## 💡 Pro Tips

- **Start with Hugging Face** for free testing
- **Use OpenAI** for final/presentation storyboards
- **Batch generate** multiple scenes to optimize costs
- **Monitor API usage** to avoid unexpected charges
- **Keep backups** of your API keys securely

---

🎬 **Your storyboards are now powered by AI!** Start creating cinematic visualizations of your scripts with professional-quality images.
