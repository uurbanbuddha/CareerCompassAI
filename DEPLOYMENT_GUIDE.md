# 🚀 Deployment Guide: CareerCompass AI

Deploy your app to production in ~30 minutes!

---

## **Prerequisites**

1. ✅ GitHub account (create at https://github.com/signup)
2. ✅ Railway account (sign up at https://railway.app)
3. ✅ Vercel account (sign up at https://vercel.com)
4. ✅ AWS credentials (you already have these for Bedrock)

---

## **STEP 1: Push to GitHub** (5 minutes)

### 1.1 Create GitHub Repository

1. Go to https://github.com/new
2. **Repository name:** `CareerCompassAI`
3. **Visibility:** Public (or Private if you prefer)
4. **DO NOT** initialize with README (we already have code)
5. Click "Create repository"

### 1.2 Push Your Code

Copy the commands GitHub shows you, or run:

```bash
cd ~/CareerCompassAI

# Add remote
git remote add origin https://github.com/YOUR_USERNAME/CareerCompassAI.git

# Push code
git branch -M main
git push -u origin main
```

Replace `YOUR_USERNAME` with your actual GitHub username.

**✅ Verify:** Refresh your GitHub repo page - you should see all files!

---

## **STEP 2: Deploy Backend to Railway** (10 minutes)

### 2.1 Create Railway Account

1. Go to https://railway.app
2. Click "Login" → Sign in with GitHub
3. Authorize Railway to access your repos

### 2.2 Create New Project

1. Click **"New Project"**
2. Select **"Deploy from GitHub repo"**
3. Choose **"CareerCompassAI"** repository
4. Railway will detect it's not a monorepo

### 2.3 Configure Backend Service

1. Click **"Add a Service"** → Select **"GitHub Repo"**
2. Choose your **CareerCompassAI** repo again
3. Railway will auto-detect Python

### 2.4 Set Root Directory

1. Click on your service
2. Go to **"Settings"**
3. Under **"Build Settings"**, set:
   - **Root Directory:** `backend`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

### 2.5 Add PostgreSQL Database

1. In your project, click **"New"** → **"Database"** → **"PostgreSQL"**
2. Railway will provision a database automatically
3. Note: Database URL will be auto-injected as `DATABASE_URL`

### 2.6 Add Environment Variables

1. Click on your backend service → **"Variables"** tab
2. Add these variables:

```
AWS_ACCESS_KEY_ID=your_aws_access_key_here
AWS_SECRET_ACCESS_KEY=your_aws_secret_access_key_here
AWS_DEFAULT_REGION=us-east-1
SECRET_KEY=generate_random_string_here
ENVIRONMENT=production
FRONTEND_URL=https://your-app.vercel.app
```

**To generate SECRET_KEY:**
```bash
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```

**To get AWS keys:**
- Go to your `~/.aws/credentials` file
- Copy `aws_access_key_id` and `aws_secret_access_key`

**For FRONTEND_URL:**
- Leave as placeholder for now (we'll update after Vercel deployment)

### 2.7 Deploy!

1. Railway will automatically deploy after you add variables
2. Go to **"Settings"** → **"Networking"** → Click **"Generate Domain"**
3. **Copy your backend URL!** (e.g., `https://careercompassai-production.up.railway.app`)

### 2.8 Initialize Database Tables

Run this command locally (replace URL with your Railway database URL from Variables tab):

```bash
# Get DATABASE_URL from Railway Variables tab
export DATABASE_URL="postgresql://postgres:..."

# Run migration
cd ~/CareerCompassAI/backend
source venv/bin/activate
python3 -c "from app.database import engine, Base; from app import models; Base.metadata.create_all(engine)"
```

**✅ Verify:** Visit `https://your-backend-url.railway.app/health` - should return `{"status":"ok"}`

---

## **STEP 3: Deploy Frontend to Vercel** (10 minutes)

### 3.1 Create Vercel Account

1. Go to https://vercel.com
2. Click "Sign Up" → Sign up with GitHub
3. Authorize Vercel to access your repos

### 3.2 Import Project

1. Click **"Add New..."** → **"Project"**
2. Find **"CareerCompassAI"** in your repo list
3. Click **"Import"**

### 3.3 Configure Build Settings

1. **Framework Preset:** Vite
2. **Root Directory:** `frontend` (click "Edit" and set this!)
3. **Build Command:** `npm run build`
4. **Output Directory:** `dist`
5. **Install Command:** `npm install`

### 3.4 Add Environment Variable

1. Under **"Environment Variables"**, click "Add"
2. Add this variable:

```
VITE_API_URL=https://your-backend-url.railway.app
```

Replace with your actual Railway backend URL from Step 2.7

### 3.5 Deploy!

1. Click **"Deploy"**
2. Wait 2-3 minutes for build to complete
3. **Copy your frontend URL!** (e.g., `https://career-compass-ai.vercel.app`)

### 3.6 Update Backend CORS

Go back to **Railway** → Your backend service → **Variables** → Update:

```
FRONTEND_URL=https://your-frontend-url.vercel.app
```

Replace with your actual Vercel URL. This fixes CORS errors.

**✅ Verify:** Open your Vercel URL in browser - app should load!

---

## **STEP 4: Test Your Deployed App** (5 minutes)

1. Open your Vercel URL
2. Click "Start Career Assessment"
3. Fill out the form
4. Submit and wait for AI roadmap generation
5. Try the chat feature

**If you get errors:**
- Check Railway logs: Service → "Deployments" → Click latest → "View Logs"
- Check Vercel logs: Deployment → "Functions" → See errors
- Common issue: CORS error → Make sure FRONTEND_URL is set correctly in Railway

---

## **STEP 5: Update API URL in Frontend (If Needed)**

If API calls are failing, update the API URL:

### Option A: Through Vercel Dashboard

1. Go to your Vercel project → "Settings" → "Environment Variables"
2. Edit `VITE_API_URL` to your Railway backend URL
3. Redeploy (Vercel → "Deployments" → "Redeploy")

### Option B: Update Code and Push

Edit `/Users/21cabbage/CareerCompassAI/frontend/src/api.js`:

```javascript
const API_URL = import.meta.env.VITE_API_URL || 'https://your-railway-url.railway.app/api';
```

Then:
```bash
cd ~/CareerCompassAI
git add .
git commit -m "Update API URL for production"
git push
```

Vercel will auto-deploy the update.

---

## **Troubleshooting**

### Backend Issues

**Error: "ModuleNotFoundError"**
- Check Railway build logs
- Ensure `requirements.txt` is correct
- Rebuild: Railway → Service → "Settings" → "Redeploy"

**Error: "Database connection failed"**
- Check `DATABASE_URL` in Railway variables
- Ensure PostgreSQL database is running (Railway → Database service)

**Error: "AWS Bedrock authentication failed"**
- Verify AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY in Railway variables
- Test credentials locally first

### Frontend Issues

**Error: "Failed to fetch" or CORS error**
- Ensure `FRONTEND_URL` is set correctly in Railway backend
- Check Railway logs for CORS-related errors
- Make sure `VITE_API_URL` in Vercel matches Railway backend URL

**Error: "404 Not Found" on refresh**
- Vercel handles this automatically for Vite/React
- If issue persists, check Vercel → "Settings" → "Rewrites"

### Database Issues

**Tables not created**
- Run the database initialization command from Step 2.8
- Or add a startup script in Railway (advanced)

---

## **Post-Deployment Checklist**

- [ ] Backend health check works: `https://backend-url/health`
- [ ] Frontend loads: `https://frontend-url`
- [ ] Assessment form submits successfully
- [ ] AI roadmap generates (wait 10-15 seconds)
- [ ] Chat functionality works
- [ ] No CORS errors in browser console (F12 → Console)
- [ ] Database is persisting data (submit 2 assessments, check Railway DB)

---

## **Your Deployed URLs**

Fill these in after deployment:

- **Frontend URL:** `https://___________________.vercel.app`
- **Backend URL:** `https://___________________.railway.app`
- **GitHub Repo:** `https://github.com/___________/CareerCompassAI`

---

## **Next Steps**

1. ✅ Test app thoroughly
2. 📹 Record demo video (see DEMO_VIDEO_SCRIPT.md)
3. 📧 Submit to Leap Finance (see SUBMISSION_EMAIL.md)

---

## **Cost Breakdown**

| Service | Free Tier | Overage Cost |
|---------|-----------|--------------|
| **Railway** | $5 credit/month | $0.000463/GB-hour (DB), $0.000002/vCPU-sec (API) |
| **Vercel** | 100 GB bandwidth/month | $20/month Pro if exceeded |
| **AWS Bedrock** | Pay per use | ~$0.003/1K input tokens, ~$0.015/1K output tokens |
| **GitHub** | Free for public repos | N/A |

**Estimated cost for 100-500 users/month:** $5-15 (mostly AWS Bedrock API calls)

---

## **Monitoring Your App**

### Railway Monitoring
- Dashboard → Your service → "Metrics"
- Monitor: CPU, Memory, Request count, Response time

### Vercel Monitoring
- Dashboard → Your project → "Analytics"
- Monitor: Page views, API calls, Bandwidth

### AWS Bedrock Costs
- AWS Console → Billing Dashboard
- Monitor Bedrock usage in "Cost Explorer"

---

## **Scaling Tips**

If your app gets traction:

1. **Railway:** Upgrade to Pro ($20/month) for better resources
2. **Vercel:** Stay on free tier (generous for most use cases)
3. **Database:** Add indexes for faster queries if DB slows down
4. **Caching:** Add Redis (Railway has addon) to cache AI responses
5. **CDN:** Vercel automatically uses CDN for frontend

---

**Need help?** Check Railway/Vercel docs or ask in their Discord communities!

**Good luck with your deployment! 🚀**
