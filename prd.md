# Hawai'i ConCon Informational Platform — REVISED PRD

## 1. Project Overview
The Hawai'i ConCon Platform is a modern, visually compelling educational website that supports HIPA's (Hawai'i Institute for Public Affairs) mission to inform the public about the 2028 Constitutional Convention vote. The platform serves as the digital hub for HIPA's **Center for Hawai'i's Constitution**, providing clear, accurate, and accessible information about Hawai'i's State Constitution and the ConCon process while enabling internal coordination for HIPA's educational campaign. Built using **Wagtail CMS** (Python/Django), it prioritizes accessibility, constitutional literacy, and nonpartisan civic education.

***

## 2. Core Objectives
- **Promote constitutional literacy** through easy-to-understand resources about Hawai'i's State Constitution
- **Foster informed public dialogue** about the ConCon process and its historical significance
- **Support educated decision-making** for the November 7, 2028 ConCon authorization vote
- **Build long-term civic capacity** by equipping citizens with tools to engage with constitutional processes
- **Provide nonpartisan, fact-based information** to counter misinformation and fear-based messaging
- **Enable HIPA team coordination** for their educational campaign efforts

***

## 3. Target Audiences
- **General Public** (Primary): Hawai'i voters and residents seeking to understand the ConCon process and make an informed decision in 2028
- **Civic Organizations & Community Leaders**: Groups interested in constitutional education and civic engagement
- **HIPA Team & Supporters** (Internal): Staff, board members, and volunteers coordinating the educational campaign

***

## 4. Features & Functional Scope

### A. **Public Educational Dashboard (Open/No Login)**
- **Hero section**: "2028: Hawai'i's Constitutional Crossroads" with key date (November 7, 2028) and call-to-action for informed participation
- **ConCon Timeline Widget**: Visual timeline showing 2028 vote → 2030 convention → ratification process, highlighting key dates and milestones
- **"What is a ConCon?" explainer**: Clear, accessible explanation emphasizing it's a way for "the People of Hawai'i—not politicians—to directly revise and improve Hawai'i's constitution"
- **Historical Impact showcase**: Interactive cards highlighting achievements of the 1978 ConCon (Hawaiian as official language, privacy rights, environmental protections, OHA creation, Campaign Spending Commission)
- **"Then vs. Now" comparison**: Visual comparison of Hawai'i in 1978 vs. 2025 (population, technology, housing, voter turnout, etc.)
- **FAQ section** addressing key voter questions, including:
  - How the blank vote rule works (Yes votes must exceed both No AND blank votes)
  - What delegates do and how they're elected
  - What issues a 2030 ConCon might address (affordability/housing, government accountability, Native Hawaiian issues, etc.)
- **Constitutional literacy resources**: Downloadable guides, pocket constitutions, educational materials
- **Event announcements**: HIPA's public ConCon education events, constitution reading groups, panel discussions
- **Contact/engagement form**: "Get involved" or "Learn more" leading to concon@hipaonline.org

### B. **HIPA Team Coordination Area (Login Required)**
- **Campaign resource library**: Upload/organize educational materials, presentations, talking points
- **Event planning tools**: Coordinate constitution reading groups, panel discussions, community presentations
- **Outreach tracking**: Manage community engagement, media contacts, partnership development
- **Document repository**: Store research, briefing documents, internal strategy materials
- **Team communication**: Simple messaging/updates system for coordinating educational efforts
- **Public engagement analytics**: Track website usage, resource downloads, event attendance

***

## 5. Technical Stack & Architecture
- **Platform**: Wagtail CMS (Python/Django stack)
- **Hosting**: Cloud hosting with SSL (HTTPS) - Heroku, DigitalOcean, or similar
- **Frontend**: Wagtail StreamField for modular content; responsive design with Hawai'i-inspired visual elements (ocean, land, sky colors)
- **Backend**: Django/PostgreSQL
- **Email integration**: For contact forms and event notifications
- **Analytics**: Google Analytics or similar for tracking public engagement
- **Security**: HTTPS, secure authentication, regular backups

***

## 6. Content Strategy & Design Guidelines
- **Voice**: Nonpartisan, educational, empowering - "We believe the people of Hawai'i deserve clear, accurate, and accessible information"
- **Key messaging**: 
  - 2028 marks 50 years since the last ConCon
  - This is about civic empowerment, not partisan politics
  - Historical context of 1978 achievements
  - Emphasis on informed decision-making
- **Visual design**: Modern, clean interface inspired by Hawai'i (ocean blues, earth tones, sunny accents)
- **Educational approach**: Constitutional literacy focus, breaking down complex processes into accessible language
- **Historical emphasis**: Highlight the transformative impact of the 1978 ConCon

***

## 7. Key Content Areas Based on HIPA Materials
- **The Preamble**: "We, the people of Hawaii... reserve the right to control our destiny"
- **ConCon Process Explanation**: Step-by-step breakdown of 2028 vote → 2030 convention → ratification
- **1978 ConCon Legacy**: Privacy rights, environmental protections, Hawaiian language recognition, OHA creation
- **Current Context**: How Hawai'i has changed since 1978 (demographics, technology, challenges)
- **Potential 2030 Issues**: Housing/affordability, government accountability, citizen empowerment, Native Hawaiian issues
- **Voter Education**: How the voting process works, importance of avoiding blank votes

***

## 8. Success Metrics
- **Public Education**: Demonstrate increased constitutional literacy and awareness of ConCon process
- **Engagement**: Track website visits, resource downloads, event participation
- **Information Quality**: Positive feedback on clarity and usefulness of materials
- **Decision Support**: Help voters feel prepared to make an informed choice in 2028
- **Campaign Coordination**: Effective internal coordination of HIPA's educational efforts

***

## 9. Implementation Roadmap
1. **Foundation Phase**: Set up Wagtail platform, design educational content structure
2. **Content Development**: Create constitutional literacy resources, ConCon explainers, historical materials
3. **Design & User Experience**: Implement Hawai'i-inspired visual design, ensure accessibility
4. **Internal Tools**: Build HIPA team coordination features, resource management
5. **Public Launch**: Go live with educational platform, begin community outreach
6. **Campaign Support**: Ongoing content updates, event promotion, resource expansion leading up to 2028

***

## 10. Alignment with HIPA's Mission
This platform directly supports HIPA's four goals for the Center for Hawai'i's Constitution:
- **Constitutional Literacy**: Through educational resources and clear explanations
- **Public Dialogue**: By providing factual foundation for informed community discussions  
- **Informed Decision-Making**: With comprehensive, nonpartisan information for the 2028 vote
- **Civic Capacity Building**: Through long-term educational resources and engagement tools

**The platform serves as the digital foundation for HIPA's nonpartisan educational mission, helping Hawai'i's people exercise their right to "control our destiny" through informed civic participation.**