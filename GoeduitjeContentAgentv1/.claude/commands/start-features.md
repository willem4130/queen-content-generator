---
name: 5-start-features
description: Launch autonomous Python development with parallel Claude instances
---

# Step 5: Start Feature Development

You will launch autonomous Python Claudes to build features from the specification.

## Your Task

### Step 1: VERIFY Prerequisites

CHECK these files exist using Read or Glob tools:
1. FEATURES.md (required)
2. pyproject.toml (required)
3. PROJECT_CONFIG.md (required)

If any are missing, tell the user what to run first.
### Step 2: CHECK Git Status

Run using Bash tool:
```bash
git status --porcelain
```

If there are uncommitted changes, tell the user:
"⚠️ You have uncommitted changes. Please commit or stash them first."

### Step 3: READ Features and Configuration

1. READ FEATURES.md to get the list of features
2. READ PROJECT_CONFIG.md to get project type and settings

### Step 4: CREATE Features in Queen Database

For EACH feature in FEATURES.md, do these steps:

#### 4a. Create the Feature
```javascript
const feature = await mcp_queen_mcp_create_feature({
  name: "[Feature name from FEATURES.md]",
  description: "[Feature description]",
  scope_details: {
    type: "[project type]",
    framework: "[framework]",
    requirements: "[from FEATURES.md]"
  }
});
```

#### 4b. Break Down into Tasks
Create 3-5 tasks per feature based on its requirements:

```javascript
// Example tasks for an API feature:
const tasks = [
  {
    name: "Create data models",
    requirements: "[specific model requirements]",
    files: ["src/project/models/[feature].py"],
    expected_results: {
      "models_created": true,
      "validation_works": true
    }
  },
  {
    name: "Build API endpoints",
    requirements: "[endpoint requirements]",
    files: ["src/project/api/routes/[feature].py"],
    expected_results: {
      "endpoints_work": true,
      "error_handling": true
    }
  },
  {
    name: "Add tests",
    requirements: "Unit and integration tests",
    files: ["tests/test_[feature].py"],
    expected_results: {
      "tests_pass": true,
      "coverage_80_percent": true
    }
  }
];

// Create each task
for (const task of tasks) {
  await mcp_queen_mcp_create_task({
    feature_id: feature.id,
    ...task
  });
}
```

#### 4c. Spawn Python Claude
```javascript
const result = await mcp_queen_mcp_spawn_python_claude({
  feature_id: feature.id,
  timeout_minutes: 20,
  custom_prompt_additions: `
    Project: ${projectName}
    Type: ${projectType}
    Framework: ${framework}
    ${database ? 'Database: ' + database : ''}
    ${aiProvider ? 'AI Provider: ' + aiProvider : ''}
  `
});
```

#### 4d. Show Progress
```
🚀 Spawned Python Claude for [feature name]
📊 Terminal ID: [terminal_id]
⏱️  Timeout: 20 minutes
```

### Step 5: HANDLE Multiple Features

If there are multiple features, you can spawn up to 3 Python Claudes in parallel:

```javascript
// Process up to 3 features simultaneously
const features = /* parsed from FEATURES.md */;
const maxParallel = Math.min(3, features.length);

for (let i = 0; i < maxParallel; i++) {
  // Create feature, tasks, and spawn Claude for features[i]
}
```

### Step 6: PROVIDE Monitoring Instructions

Tell the user how to monitor progress:

```
🎯 Autonomous Development Started!

[Number] Python Claude(s) now working on your features:
- Feature 1: [name] (Terminal: [id])
- Feature 2: [name] (Terminal: [id])
[etc.]

📊 To monitor progress:
1. Check the terminal windows for live output
2. Claudes will update task status automatically
3. They'll request validation when complete

⏱️ Estimated time: 15-20 minutes per feature

📡 The Claudes are working autonomously. You can:
- Continue with other work
- Monitor their terminals
- Wait for them to complete
```

### Step 7: EXPLAIN What Happens Next

Tell the user:

```
ℹ️ What the Python Claudes will do:
1. Read feature requirements
2. Implement code with best practices
3. Write comprehensive tests
4. Run pytest to verify
5. Check types with mypy
6. Format code with ruff
7. Update task status in real-time
8. Request validation when complete

🏁 When they finish:
- Run /check to validate all features
- Fix any issues identified
- Run /merge-feature to merge to main
```

## Important Reminders

- ALWAYS check prerequisites before starting
- ALWAYS read both FEATURES.md and PROJECT_CONFIG.md
- ALWAYS create features and tasks in Queen database before spawning
- MAXIMUM 3 parallel Python Claudes
- ALWAYS provide clear monitoring instructions
- ALWAYS explain what the Claudes will do autonomously

## Error Handling

If spawning fails:
1. Check that Queen MCP server is running
2. Verify feature was created successfully
3. Check system resources
4. Try spawning one at a time instead of parallel

## Success Criteria

- Features created in database ✓
- Tasks created with clear requirements ✓
- Python Claudes spawned successfully ✓
- User knows how to monitor progress ✓
- User knows next steps ✓