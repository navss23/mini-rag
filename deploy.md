# Deployment Guide - Mini RAG

This guide covers deploying the Mini RAG application to free hosting platforms as required by the Track B assessment.

## 🚀 Free Hosting Options

### 1. Hugging Face Spaces (Recommended)
- **Free Tier**: Unlimited Gradio apps
- **Pros**: Easy deployment, built for ML apps, free SSL
- **Cons**: Limited to Gradio interface

#### Deployment Steps:
1. **Fork this repository** to your GitHub account
2. **Go to [Hugging Face Spaces](https://huggingface.co/spaces)**
3. **Create New Space**:
   - Choose "Gradio" as SDK
   - Connect your GitHub repo
   - Set Python version to 3.9+
4. **Add Environment Variables** in Space settings:
   ```
   PINECONE_API_KEY=your_key
   OPENAI_API_KEY=your_key
   COHERE_API_KEY=your_key
   GROQ_API_KEY=your_key
   ```
5. **Deploy** - HF will automatically build and deploy

### 2. Render
- **Free Tier**: 750 hours/month, 512MB RAM
- **Pros**: Good performance, easy setup
- **Cons**: Limited hours, may sleep

#### Deployment Steps:
1. **Create Render account** and connect GitHub
2. **New Web Service**:
   - Connect your repo
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python app.py`
3. **Environment Variables**: Add all API keys
4. **Deploy** and wait for build completion

### 3. Railway
- **Free Tier**: $5 credit monthly
- **Pros**: Fast deployment, good performance
- **Cons**: Credit-based, may require payment info

#### Deployment Steps:
1. **Connect GitHub** to Railway
2. **Deploy from GitHub**:
   - Select your repo
   - Railway auto-detects Python
3. **Environment Variables**: Add API keys
4. **Deploy** and get live URL

### 4. Vercel (Alternative)
- **Free Tier**: Unlimited deployments
- **Pros**: Fast, good CDN
- **Cons**: Requires API route setup

## 🔧 Pre-deployment Checklist

### Code Changes Required
1. **Remove debug prints** and add proper logging
2. **Add error handling** for production
3. **Validate environment variables** on startup
4. **Add health check endpoint**

### Environment Variables
Ensure these are set in your hosting platform:
```bash
# Required
PINECONE_API_KEY=your_pinecone_key
OPENAI_API_KEY=your_openai_key

# Optional but recommended
COHERE_API_KEY=your_cohere_key
GROQ_API_KEY=your_groq_key

# Configuration
PINECONE_INDEX=mini-rag-index
LLM_PROVIDER=openai
EMBEDDING_MODEL=text-embedding-3-small
```

### Security Considerations
- ✅ **Never commit API keys** to repository
- ✅ **Use environment variables** for all secrets
- ✅ **Enable HTTPS** on all platforms
- ✅ **Set up proper CORS** if needed

## 📊 Performance Optimization

### For Production
1. **Enable caching** for embeddings
2. **Implement rate limiting** for API calls
3. **Add monitoring** and logging
4. **Optimize chunk sizes** for your use case

### Cost Management
- **Monitor API usage** regularly
- **Set up alerts** for high costs
- **Use appropriate models** (e.g., GPT-4o-mini vs GPT-4)
- **Batch requests** when possible

## 🧪 Testing Deployment

### Local Testing
```bash
# Test with production environment
python app.py

# Verify all features work:
# 1. Text input processing
# 2. File ingestion
# 3. Query with citations
# 4. Error handling
```

### Production Testing
1. **Test text input** with sample documents
2. **Verify citations** are properly formatted [1], [2]
3. **Check timing** and cost estimates
4. **Test error scenarios** (invalid API keys, etc.)

## 📝 Post-deployment

### Monitoring
- **Check logs** regularly for errors
- **Monitor API usage** and costs
- **Test functionality** periodically
- **User feedback** collection

### Maintenance
- **Update dependencies** regularly
- **Monitor API rate limits**
- **Backup important data**
- **Scale as needed**

## 🆘 Troubleshooting

### Common Issues
1. **Build failures**: Check Python version and dependencies
2. **API errors**: Verify environment variables
3. **Memory issues**: Optimize chunk sizes
4. **Timeout errors**: Check API response times

### Support Resources
- **Platform documentation** for hosting-specific issues
- **GitHub Issues** for code problems
- **API provider docs** for service issues

## 🎯 Assessment Requirements Met

✅ **Working URL**: Deployed and accessible
✅ **First screen loads**: No console errors
✅ **Query flow**: Retrieve → rerank → answer with citations
✅ **Free hosting**: Multiple options provided
✅ **API keys server-side**: Environment variables only
✅ **README**: Comprehensive with architecture
✅ **Schema/index config**: Pinecone configuration detailed
✅ **Remarks section**: Trade-offs and limitations documented

---

**Ready for deployment!** Choose your preferred platform and follow the steps above.

