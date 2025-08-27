## Wagtail CMS Site Generation Prompt

### Project Goal
Design a Wagtail CMS website that serves dual purposes: (1) public education about Hawaiʻi's constitutional convention process, and (2) private coordination workspace for HIPA's constitutional convention working group, with clear content separation based on provided source materials.

### Content Analysis Summary
**Public Content** (Info Sheet + Presentation): Neutral explanations of Article XVII mechanics, 2028 ballot question, 2030 timeline, 1978 ConCon outcomes, basic FAQ responses - all educational and non-advocacy.

**Private Content** (Internal + External Briefings): Strategic analysis, opposition research, polling synthesis, campaign tactics, cost framing debates, stakeholder mapping, operational planning, and lessons learned from 2018 defeat.

***

## **1. SITE HIERARCHY & STRUCTURE**

### Public Site (Open Access)
```
HOME
├── What Is a Constitutional Convention?
│   ├── Basic Process Overview
│   ├── Article XVII Summary
│   └── Delegate Selection & Ratification
├── 2028 Ballot Question
│   ├── Ballot Mechanics & Timeline
│   ├── What Happens If Yes/No
│   └── Blank Vote Rule Explanation
├── 2030 Convention Timeline
│   ├── Legislative Setup Phase
│   ├── Delegate Election (May 2030)
│   ├── Convention Period (June-August)
│   └── Ratification Vote (November 2030)
├── 1978 Convention Highlights
│   ├── Key Achievements Overview
│   ├── Privacy Rights
│   ├── Environmental Protections
│   ├── Native Hawaiian Rights & OHA
│   ├── Hawaiian Language Official Status
│   └── Campaign Spending Commission
├── Frequently Asked Questions
├── Resources & Further Reading
├── Events & Community Engagement
└── Get Involved / Contact
```

### Private Workspace (Login Required)
```
WORKING GROUP HUB
├── Strategy & Planning
│   ├── Campaign Analysis
│   ├── Messaging Framework
│   ├── Opposition Research
│   └── Stakeholder Mapping
├── Research Library
│   ├── Legal Research & Citations
│   ├── Historical Analysis
│   ├── Cost Studies & Estimates
│   └── Polling Data & Analysis
├── Content Development
│   ├── Draft Briefings (Review Workflow)
│   ├── Talking Points Repository
│   ├── FAQ Response Development
│   └── Public Content Review Queue
├── Operations & Coordination
│   ├── Internal Timeline & Milestones
│   ├── Task Management
│   ├── Meeting Notes & Minutes
│   └── Team Communication
└── Document Library (Private Collections)
    ├── Internal Briefs
    ├── Strategic Memos
    ├── Research Reports
    └── Confidential Materials
```

***

## **2. WAGTAIL PAGE MODELS & CONTENT TYPES**

### Public Page Models
```python
# Landing Page
- Hero Section (StreamField)
- Key Message Blocks
- Timeline Preview
- Event Highlights
- Call-to-Action Buttons

# Explainer Pages
- Page Title & Summary
- Content Sections (StreamField)
- FAQ Integration
- Related Resources
- Citation Management

# Timeline Pages
- Interactive Timeline Blocks
- Milestone Details
- Legal Reference Citations
- Process Flow Diagrams

# Resource Pages
- Document Library (Public)
- External Link Collections
- Search & Filter Functionality
- Tag-based Organization
```

### Private Page Models
```python
# Strategy Pages (Group Restricted)
- Document Status Tracking
- Review Workflow Integration
- Access Control by User Groups
- Version Control & History

# Research Repository
- Source Documentation
- Annotation System
- Cross-reference Linking
- Sensitivity Classifications

# Collaboration Tools
- Comment System
- Task Assignment
- Progress Tracking
- Team Communication
```

***

## **3. NAVIGATION & LANDING PAGE LAYOUT**

### Public Landing Page Design
**Header Navigation:**
- What Is a ConCon? | 2028 Ballot | Timeline | 1978 Highlights | FAQ | Events | Resources

**Hero Section:**
- Primary headline: "Understanding Hawaiʻi's Constitutional Convention"
- Subhead: "Learn about the 2028 ballot question and what it means for Hawaiʻi"
- CTA buttons: "2028 Ballot Basics" | "How ConCons Work"

**Key Information Blocks:**
1. **2028 Decision** - Ballot question mechanics, voting date
2. **Process Overview** - 3-step process visualization
3. **Historical Context** - 1978 achievements summary
4. **Timeline** - What happens if approved

**Community Engagement Section:**
- Upcoming events
- Newsletter signup
- Public forums information

### Private Workspace Navigation
**Dashboard-style layout** with:
- Quick access tiles for active projects
- Recent document updates
- Task notifications
- Team activity feed

***

## **4. PRIVACY & ACCESS CONTROLS**

### Wagtail Configuration
```python
# User Groups & Permissions
GROUPS = {
    'Public Editors': ['edit_public_pages', 'publish_public'],
    'Research Team': ['access_private_pages', 'edit_research'],
    'Strategy Team': ['access_all_private', 'edit_strategy'],
    'Administrators': ['full_access']
}

# Private Page Settings
PRIVATE_AREAS = [
    'Working Group Hub',
    'Strategy & Planning',
    'Research Library',
    'Document Collections'
]

# Document Security
PRIVATE_COLLECTIONS = {
    'Internal Briefs': 'strategy_team_only',
    'Research Data': 'research_team_plus',
    'Meeting Notes': 'working_group_access'
}
```

### Access Control Implementation
- **Public sections**: Open access, SEO optimized
- **Private workspace**: Login required, group-based permissions
- **Sensitive documents**: Private collections with restricted URLs
- **Review workflows**: Draft → Review → Approve → Publish

***

## **5. USER JOURNEYS**

### Public Users

**Curious Citizen Journey:**
`Home Page → Educational Content → Engagement Opportunities → Newsletter/Event Signup`
- Entry: Landing page hero or search result
- Education: "What Is a ConCon?" → Timeline → 1978 Highlights
- Engagement: FAQ section → Community events listing
- Action: Newsletter subscription, event registration, sharing content

**Voter Journey:**
`2028 Ballot Question → Process Information → Historical Context → Informed Decision`
- Entry: Direct link to ballot information or navigation
- Information: Ballot mechanics → Timeline → Ratification process
- Registration: Voter resources, important dates
- Participation: Understanding implications, sharing knowledge

**Media Journey:**
`Resources Section → Background Materials → Story Development → Coverage Tools`
- Entry: Media-specific landing or resources page
- Resources: Fact sheets, historical data, expert contacts
- Story: Downloadable graphics, quote banks, timeline graphics
- Coverage: Press releases, event calendar, interview opportunities

**Educator Journey:**
`Educational Materials → Classroom Resources → Student Activities → Civic Engagement`
- Entry: Education-focused content or teacher resources
- Materials: Lesson plans, infographics, constitutional basics
- Classroom: Discussion guides, student handouts, activities
- Student engagement: Mock conventions, debate frameworks, civic participation

### Working Group Members

**Team Member Daily Workflow:**
`Login → Dashboard → Task Review → Collaborative Work → Progress Update`
- Entry: Secure login with role-based dashboard
- Dashboard: Personal tasks, team updates, document alerts
- Tasks: Research assignments, content review, strategic planning
- Collaboration: Document editing, team discussions, decision tracking

**Strategy Session Workflow:**
`Meeting Prep → Document Access → Live Discussion → Decision Recording → Follow-up Tasks`
- Preparation: Agenda access, background documents, previous decisions
- Documents: Strategic briefs, polling data, opposition research
- Discussion: Real-time collaboration tools, shared note-taking
- Decision: Action items, responsibility assignment, timeline setting

**Outreach Campaign Workflow:**
`Campaign Planning → Resource Development → Implementation Tools → Results Tracking`
- Planning: Target audience analysis, messaging development, timeline creation
- Tools: Content templates, social media assets, communication plans
- Implementation: Campaign launch, content distribution, event coordination
- Reporting: Metrics tracking, effectiveness analysis, strategy adjustment

***

## **6. CONTENT MIGRATION STRATEGY**

### Public Content Sources
**From Info Sheet & Presentation:**
- Constitutional convention explainer → "What Is a ConCon?" page
- 2028 ballot mechanics → "2028 Ballot Question" page
- Timeline information → "2030 Convention Timeline" page
- 1978 achievements → "Convention Highlights" section
- Article XVII summary → FAQ and reference pages

### Private Content Sources
**From Internal/External Briefings:**
- Strategic analysis → Strategy & Planning section
- Opposition research → Research Library (restricted)
- Polling data → Research Repository
- Cost analysis → Internal briefing documents
- Campaign lessons → Strategy documentation
- Stakeholder mapping → Private coordination tools

### Content Transformation Rules
- **Neutralize advocacy language** for public pages
- **Add citations** for all factual claims
- **Separate strategy from facts** clearly
- **Create FAQ responses** from common concerns in briefings
- **Develop public summaries** of complex private analysis

***

## **7. REUSABLE COMPONENTS & SNIPPETS**

### StreamField Blocks
```python
# Public Components
- ConCon Process Steps Block
- Timeline Visualization Block
- Achievement Highlight Cards
- FAQ Accordion Block
- Resource Link Collections
- Event Calendar Integration
- Citation Reference Block

# Private Components
- Document Review Block
- Task Assignment Block
- Strategy Analysis Block
- Research Annotation Block
- Team Communication Block
- Progress Tracking Block
```

### Global Snippets
- Constitutional Article References
- Key Dates & Deadlines
- Contact Information
- Legal Disclaimers
- Event Information

***

## **8. TECHNICAL SPECIFICATIONS**

### Required Wagtail Features
- **Private Pages** with group restrictions
- **Private Collections** for sensitive documents
- **StreamFields** for flexible content blocks
- **Workflow Management** for content review
- **Search & Filtering** for resource discovery
- **User Authentication** with group-based access
- **Version Control** for collaborative editing

### Integration Requirements
- **Email signup** for public engagement
- **Event management** for community outreach
- **Document versioning** for collaborative work
- **Comment system** for internal review
- **Analytics tracking** (public pages only)

***

## **9. SUCCESS METRICS & GOALS**

### Public Site Objectives
- Increase constitutional literacy
- Provide neutral, factual information
- Facilitate informed decision-making
- Build community engagement

### Private Workspace Objectives
- Streamline team collaboration
- Organize research and strategy
- Maintain information security
- Support effective coordination

***

**Implementation Priority:**
1. Core public pages with essential ConCon information
2. Basic private workspace with document management
3. Advanced collaboration tools and workflows
4. Integration features and optimization

This structure ensures clear separation between public education and private coordination while maintaining the integrity and neutrality of public-facing content based on your source materials. The user journeys provide concrete pathways that will inform both the information architecture and user interface design, ensuring the site serves both its educational mission and operational needs effectively.
