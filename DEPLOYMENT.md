# 🚀 Deployment Guide

## Deploy to Streamlit Community Cloud

This guide will help you deploy the Universal Image Converter as a free web app using GitHub and Streamlit Community Cloud.

## Prerequisites

- GitHub account (free): https://github.com/signup
- Streamlit Community Cloud account (free, sign in with GitHub): https://share.streamlit.io/

## Step-by-Step Deployment

### 1. Initialize Git Repository

Open your terminal and navigate to the project directory:

```bash
cd /Users/jishnuma/.gemini/antigravity/playground/metallic-whirlpool
```

Initialize Git and make your first commit:

```bash
git init
git add .
git commit -m "Initial commit: Universal Image Converter"
```

### 2. Create GitHub Repository

1. Go to https://github.com/new
2. Fill in the repository details:
   - **Repository name**: `universal-image-converter` (or your preferred name)
   - **Description**: "A web app to convert images between PNG, JPG, WEBP, BMP, TIFF, and SVG formats"
   - **Visibility**: Public (required for free Streamlit hosting)
   - **DO NOT** check "Initialize this repository with a README" (we already have one)
3. Click **"Create repository"**

### 3. Push Code to GitHub

After creating the repository, GitHub will show you commands. Use these (replace `YOUR_USERNAME` with your GitHub username):

```bash
git remote add origin https://github.com/YOUR_USERNAME/universal-image-converter.git
git branch -M main
git push -u origin main
```

### 4. Deploy to Streamlit Community Cloud

1. Go to https://share.streamlit.io/
2. Click **"Sign in with GitHub"** and authorize Streamlit
3. Click **"New app"** button
4. Fill in the deployment form:
   - **Repository**: Select `YOUR_USERNAME/universal-image-converter`
   - **Branch**: `main`
   - **Main file path**: `image_converter.py`
   - **App URL** (optional): Choose a custom subdomain or use the auto-generated one
5. Click **"Deploy!"**

### 5. Wait for Deployment

- Streamlit will install dependencies and deploy your app
- This usually takes 2-5 minutes
- You'll see a build log showing the progress
- Once complete, your app will be live at: `https://YOUR_APP_NAME.streamlit.app`

## Configuration Files Explained

### `.streamlit/config.toml`
Configures the app's theme and server settings for cloud deployment.

### `packages.txt`
Lists system-level dependencies (libcairo2-dev, pkg-config) required for SVG conversion on Streamlit Cloud's Linux environment.

### `requirements.txt`
Python package dependencies installed via pip.

## Updating Your Deployed App

Whenever you push changes to GitHub, Streamlit will automatically redeploy:

```bash
# Make your changes, then:
git add .
git commit -m "Description of changes"
git push
```

The app will automatically update within a few minutes.

## Troubleshooting

### Build Fails with cairosvg Error
- Ensure `packages.txt` contains `libcairo2-dev` and `pkg-config`
- Check the build logs for specific error messages

### App Crashes on Startup
- Check the Streamlit Cloud logs (available in the dashboard)
- Verify all dependencies in `requirements.txt` are compatible

### File Upload Issues
- Streamlit Cloud has a 200MB file upload limit
- For large files, consider adding file size validation

## Managing Your App

Access your app dashboard at https://share.streamlit.io/:
- **View logs**: Real-time application logs
- **Reboot app**: Restart if needed
- **Delete app**: Remove the deployment
- **Settings**: Configure custom domains, secrets, etc.

## Free Tier Limits

Streamlit Community Cloud free tier includes:
- ✅ Unlimited public apps
- ✅ 1 GB RAM per app
- ✅ Auto-scaling
- ✅ HTTPS enabled
- ✅ Community support

## Next Steps

After deployment:
1. Share your app URL with users
2. Add the live URL to your GitHub README
3. Monitor usage via Streamlit Cloud dashboard
4. Collect feedback and iterate

## Support

- **Streamlit Docs**: https://docs.streamlit.io/
- **Community Forum**: https://discuss.streamlit.io/
- **GitHub Issues**: Report bugs in your repository

---

🎉 **Congratulations!** Your Universal Image Converter is now live on the web!
