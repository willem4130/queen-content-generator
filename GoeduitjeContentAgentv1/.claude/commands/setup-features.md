---
name: 4-setup-features
description: Create feature specifications through interactive planning session for Python projects
---

# Step 4: Setup Features - Choose What to Build 🎯

You will conduct an interactive planning session to create feature specifications.

## Your Task

### Step 1: DISCOVER What the User Wants

ASK: "What features do you want to build for your Python project?"

> **Time to add features to your project!**
> The MCP tools will analyze your feature list and generate the right components automatically.

## Prerequisites

Make sure you've completed:
1. ✅ Step 1: Chosen your project type
2. ✅ Step 2: Setup foundation
3. ✅ Step 3: Setup UI (optional but recommended)

**Ensure you receive a clear description of features before proceeding.**
If vague (e.g., "something with users"), ask: "Can you be more specific? What functionality do you need?"

Listen to their response and help them break it down into discrete features.

### Step 2: APPLY the One User Goal = One Feature Rule

**When the user describes features, help them scope properly:**

**For API Projects:**
- "I need user authentication" → ONE feature including login, register, JWT tokens, middleware
- "I want data export" → ONE feature including all formats (CSV, JSON, Excel)

**For CLI Projects:**
- "Database migration commands" → ONE feature with init, migrate, rollback, status
- "File processing" → ONE feature with read, transform, output commands

**For AI Projects:**
- "Chatbot functionality" → ONE feature with prompts, tools, memory, responses
- "Document analysis" → ONE feature with parsing, embeddings, search, summary

**For Automation:**
- "Data pipeline" → ONE feature with ETL and scheduling
- "Monitoring" → ONE feature with health checks, alerts, reporting

### Step 3: CLARIFY Requirements for Each Feature

For each feature the user wants, ASK:
1. "What specific functionality does this need?"
   **Ensure you get concrete requirements, not vague descriptions**
2. "What are the success criteria?"
   **Ensure you get measurable criteria before proceeding**
3. "Any performance requirements?"
4. "Security considerations?"

**Do not create FEATURES.md until all questions are answered for each feature.**

### Step 4: CREATE FEATURES.md Specification

Using the Write tool, create FEATURES.md with this structure for EACH feature:

```markdown
# Python Project Features

## Feature 1: [Feature Name]

**Type**: [Project type from config]
**Framework**: [Framework being used]

**User Story**: As a [user], I want to [action] so that [benefit]

**Requirements**:
- Functional requirement 1
- Functional requirement 2
- Performance requirement
- Security requirement

**Technical Components**:
- `src/[project]/features/[feature]/` - Feature module
- `src/[project]/models/[feature].py` - Data models
- `tests/test_[feature].py` - Test suite

**API Endpoints** (if applicable):
- POST /api/[resource] - Create
- GET /api/[resource] - List/Read
- PUT /api/[resource]/{id} - Update
- DELETE /api/[resource]/{id} - Delete

**CLI Commands** (if applicable):
- `app [feature] create` - Create resource
- `app [feature] list` - List resources
- `app [feature] update` - Update resource

**AI Tools** (if applicable):
- Tool 1: Description and purpose
- Tool 2: Description and purpose

**Database Models** (if applicable):
- Table: [name] - columns and relationships
- Indexes: Performance optimizations

**Success Criteria**:
- [ ] All endpoints/commands work
- [ ] Tests pass with >80% coverage
- [ ] Error handling complete
- [ ] Documentation updated
- [ ] Type hints complete
```

### Step 5: REVIEW with User

After creating FEATURES.md, show the user a summary:

```
📋 Feature Specification Created!

Features planned:
1. [Feature 1 name] - [brief description]
2. [Feature 2 name] - [brief description]
[etc.]

Specification saved to FEATURES.md

✅ Ready for autonomous development!
Next step: Run /5-start-features to launch Python Claudes
```

### Step 6: CONFIRM Before Proceeding

ASK: "Does this feature breakdown look correct? Should I adjust anything before we start development?"

**Ensure you receive explicit confirmation (yes/no) before finalizing.**
- If "yes" → Save and proceed
- If "no" → Ask what needs to be changed and update accordingly
- If unclear → Ask: "Please confirm: Is this correct? (yes/no)"

If they want changes, update FEATURES.md accordingly.

## Important Reminders

- ALWAYS interact with the user - don't assume requirements
- ALWAYS apply the "One User Goal = One Feature" rule
- ALWAYS write comprehensive specs to FEATURES.md
- ALWAYS review the plan with the user before proceeding
- ALWAYS mention /4-start-features as the next step

## Example Feature Specification

```markdown
## Feature: User Authentication API

**User Story**: As a developer, I want secure user authentication so that my API is protected

**Requirements**:
- User registration with email validation
- Login with JWT token generation
- Token refresh mechanism
- Password reset functionality
- Role-based access control

**Technical Components**:
- `src/project/models/user.py` - User model with password hashing
- `src/project/api/routes/auth.py` - Authentication endpoints
- `src/project/middleware/auth.py` - JWT validation middleware
- `src/project/services/email.py` - Email service for verification

**API Endpoints**:
- POST /api/auth/register - User registration
- POST /api/auth/login - User login
- POST /api/auth/refresh - Token refresh
- POST /api/auth/reset-password - Password reset

**Success Criteria**:
- [ ] All endpoints return proper status codes
- [ ] Passwords are hashed with bcrypt
- [ ] JWT tokens expire after 30 minutes
- [ ] Refresh tokens work correctly
- [ ] Email verification sends within 5 seconds
- [ ] Tests achieve 90% coverage
```