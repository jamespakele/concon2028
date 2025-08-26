# Hawai‘i ConCon Informational Platform — FINAL PRD

## 1. Project Overview

The Hawai‘i ConCon Platform is a modern, visually compelling dashboard and private collaboration space that educates the public about the 2028 Constitutional Convention vote, demystifies related processes, and enables the ConCon working group (C4) to coordinate securely. Built using **Wagtail CMS** (Python/Django), it prioritizes accessibility, clarity, and trust for all users.

***

## 2. Core Objectives

- **Empower voters** with clear, accurate, and visually engaging information about the State Constitution and the ConCon process
- **Reduce misinformation** and provide answers in an intuitive public dashboard
- **Enable internal C4 collaboration** via a secure, private repository and coordination tools
- **Support future feature expansion** with a customizable, open platform

***

## 3. Target Audiences

- **General Public** (Dashboard): Voters, community members, anyone needing quick understanding and context on the ConCon process
- **C4 Committee/ConCon Stakeholders** (Private): Working group members managing research, documentation, and collaboration

***

## 4. Features & Functional Scope

### A. **Public Dashboard (Open/No Login)**
- **Responsive, mobile-first design:** Fluid on all screen sizes
- **Visual hero/intro card:** What, why, and timeline highlights for ConCon 2028
- **Key date/timeline widget:** Interactive or icon-based, showing ballot/voting cycle, key milestones
- **“What is a ConCon?” card:** Brief, icon-enhanced summary with expandable/“more info” option
- **FAQ cards:** Prominent, clickable answers to top 3–5 voter questions (including blank vote rule), with flip/expand for details
- **History/impact highlights:** Carousel or rotating card with punchy facts (e.g., “1978: Hawaiian language official!”)
- **Did-You-Know facts:** Brief, rotating micro-facts to catch attention
- **Contact card/form:** Simple modal or card/button (routes to admin)
- **Colorful, modern look:** Inspired by Hawai‘i (ocean, land, sky, sunshine), big readable text, icons, lots of whitespace
- **Dark/light mode**
- **Minimal navigation:** All key info on single page/dashboard; deeper links as needed
- **Basic analytics integration** (e.g., Google Analytics or similar)

### B. **C4 Private Section (Login Required)**
- **Secure authentication:** Use default Wagtail/Django Auth
- **Document repository (“vault”):** Upload/download/organize meeting agendas, notes, strategy docs
- **Simple meeting notes log:** Chronological or tagged upload area for C4 meeting minutes
- **User roles:** “Admin” (full access), “Member” (working group, upload/edit), “Read only” (for select stakeholders)
- **Simple folder/tags for document organization**
- **No advanced workflow/AI/search until later (MVP = upload, download, view, basic organize only)**

***

## 5. Technical Stack & Architecture

- **Platform:** Wagtail CMS (Python/Django stack)
    - Hosted on Heroku, DigitalOcean, or similar cloud with SSL (HTTPS)
- **Frontend:** Wagtail StreamField/cards for modular dashboard layout; Tailwind CSS or Bootstrap for styling
- **Backend:** Django/PostgreSQL (cloud-managed)
- **Email/contact:** SMTP or transactional email plugin for contact form routing
- **Security:** HTTPS, session timeouts, Django admin hardening, automatic backups

***

## 6. Content & Design Guidelines

- **Voice:** Nonpartisan, empowering, clear, easy for non-experts
- **Visuals:** Use icons, local imagery/colors, minimal text per section, micro-animations for engagement
- **Navigation:** One-page dashboard (anchors/cards), with links to deeper “About”, FAQ, history pages as necessary
- **Accessibility:** WCAG 2.1 level AA or higher, adjustable contrast, ARIA roles for key widgets

***

## 7. Out of Scope for MVP/Launch

- No multilingual support (English only at launch)
- No community forums/user-generated public comments
- No AI search, case law tools, or complex internal workflows until v2+
- No delegate tracking, amendment simulators, or live collaboration (for now)

***

## 8. Success Metrics

- **Public:** 1,000+ visits and positive feedback before election; users report increased understanding
- **Internal:** 3+ C4 members using private section; documents centrally managed with minimal admin support
- **Performance:** Site loads <3s, >99% uptime during election season
- **Accessibility and satisfaction:** Positive responses in periodic surveys

***

## 9. Implementation Roadmap

1. **Kickoff:** Confirm stakeholder buy-in, gather design inspiration, assign roles
2. **Design phase:** Rapid prototype in Figma or directly in Wagtail; test card/widget layout and visual style
3. **MVP Build:** Deploy Wagtail, implement dashboard, add authentication, setup document vault
4. **Populate content:** Write/curate all core dashboard micro-content, cards, FAQs, and upload C4 docs
5. **Testing:** Public and private (C4) user testing for ease, accuracy, visual appeal, and access
6. **Launch:** Go live, collect feedback, plan v2 and post-election expansion

***

## 10. Key Decision Confirmation

- **Platform:** Wagtail CMS for both public and private sections for modularity, security, and customization
- **Dashboard, not blog:** Informational one-page dashboard with non-blog-centric navigation and experience
- **Expand later as needed:** Foundation allows easy future add-ons; keep launch focused/small

***

**This PRD summarizes all prior discussion, feature choices, and MVP clarifications. Your launch will be modern, concise, visually rich, easily navigable, and ready to scale for deeper civic engagement post-electoral cycle.**