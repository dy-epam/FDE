CodeMie stores your config as 'profile' and it connects your EPAM credentials to respective models through EPAM wrapper. 

By default you are using your individual budget tied to a virtual project named after your email.

If you run out of your individual budget - please drop Klimentiy Misyuchenko a message. He will add you to shared project so you can switch budgets. 

# Check your profile(s)
You can check your current setup via command 
```
> codemie profile list
```
and the output should be something like this: 
```
PS C:\Users\Klimentiy_Misyuchenk> codemie profile list
📁 Showing profiles from both local (.codemie/) and global (~/.codemie/) configs
📋 All Profiles:

Profile      │ epam-individual-sonnet46
Provider     │ ai-run-sso
Model        │ claude-sonnet-4-6
CodeMie URL  │ https://codemie.lab.epam.com
  [Local]
──────────────────────────────────────────────────
Profile      │ epam-individual-qwencoder480b (Active)
Provider     │ ai-run-sso
Model        │ qwen.qwen3-coder-480b-a35b-v1
CodeMie URL  │ https://codemie.lab.epam.com
  [Local]
─────────────────────────────────────────────────
```

# Create new profile
I suggest you to create a new profile (config) and not override your current one as you can later switch between them and try different models (and different budgets)
## Step 1
```
> codemie setup
```
You will be prompted to `Add a new profile`. 

## Step 2
You will be prompted to pick a storage for your profile. 

## Step 3
You will be prompted to select your LLM provider. Pick `CodeMie SSO - Enterprise SSO Authentication with centralized model management` as previously. Confirm default URL and wait for browser authentication to complete.

## Step 4
After a successful authentication codemie will fetch a list of available projects and you should see an entry `epmd-weai` there: 
```
🔐 Authenticating via browser...

Opening browser for authentication...
✓ Authentication successful!

📂 Fetching available projects...

Found 3 accessible project(s)
? Select your project: (Use arrow keys)
❯ epmd-weai
  klimentiy_misyuchenko@epam.com
  Klimentiy_Misyuchenko@epam.com
```
Pick `epmd-weai` and proceed.

## Step 5
You will be prompted to select your model from a list of available models. This course is tailored around `claude-4-5-sonnet` model hence please pick it.
```
Found 3 accessible project(s)
? Select your project: epmd-weai
✓ Selected project: epmd-weai
✓ Auto-selected LiteLLM integration: epmd-weai

✔ Found 30 available models
? Choose a model (30 available): (Use arrow keys)
❯ ⭐ claude-sonnet-4-6
  ⭐ claude-sonnet-4-6-vertex
  claude-4-5-sonnet
  claude-4-5-sonnet-vertex
  claude-haiku-4-5-20251001
  claude-opus-4-5-20251101
  claude-opus-4-6-20260205
  claude-opus-4-6-vertex
  claude-opus-4-7
  claude-sonnet-4-5-20250929
  codemie
  deepseek-r1
  gemini-3-flash
  gemini-3.1-flash-image-preview
  gemini-3.1-pro
(Move up and down to reveal more choices)
```
Sidenote: you can create more profiles with different models to try but model list is *evolving* hence we cannot guarantee that models stay available

## Step 6
Name your profile/config. This is free text but we recommend to give meaningful names for convenience like `<provider>-<project>-<model>`. E.g: 
```
Profile      │ epam-individual-sonnet46
Profile      │ epam-individual-qwencoder480b
Profile      │ epam-epmd-weai-sonnet46
Profile      │ epam-epmd-weai-opus46

Profile      │ litellm-nyse-airu-opus46
```
You will be prompted to switch to this profile.

## Step 7
Verify your profile config via 
```
> codemie profile list
```
To switch between models use
```
codemie profile switch
```