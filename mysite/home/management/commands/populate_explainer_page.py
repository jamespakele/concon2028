from django.core.management.base import BaseCommand
from wagtail.models import Site
from home.models import ConConExplainerPage, HomePage


class Command(BaseCommand):
    help = 'Create and populate a ConConExplainer page with default content'

    def handle(self, *args, **options):
        # Get the default site and its root page
        site = Site.objects.get(is_default_site=True)
        root_page = site.root_page

        # Check if ConConExplainerPage already exists
        existing_page = ConConExplainerPage.objects.first()
        if existing_page:
            self.stdout.write(
                self.style.WARNING('ConConExplainer page already exists. Updating content...')
            )
            page = existing_page
        else:
            # Create new ConConExplainerPage
            page = ConConExplainerPage(
                title='What is a ConCon?',
                slug='what-is-concon',
                search_description='Learn what a Constitutional Convention (ConCon) is, how the process works, and why Hawaiʻi\'s 2028 ConCon vote matters. Comprehensive guide to Article XVII and the constitutional revision process.',
            )
            root_page.add_child(instance=page)
            self.stdout.write(
                self.style.SUCCESS('Created new ConConExplainer page')
            )

        # Default content for the page
        default_content = [
            # Process Steps Block
            {
                'type': 'process_steps',
                'value': {
                    'heading': 'How the Constitutional Convention Process Works',
                    'intro_text': '<p>The Constitutional Convention process is designed to put power directly in the hands of Hawaiʻi\'s people. Here\'s how it works from start to finish:</p>',
                    'steps': [
                        {
                            'step_number': 1,
                            'title': '2028 Authorization Vote',
                            'date_range': 'November 7, 2028',
                            'description': '<p>Hawaiʻi voters decide whether to call a Constitutional Convention. For a ConCon to be authorized, "Yes" votes must exceed both "No" votes AND blank/invalid votes.</p>',
                            'icon': 'fas fa-vote-yea'
                        },
                        {
                            'step_number': 2,
                            'title': 'Delegate Election',
                            'date_range': 'Spring 2030',
                            'description': '<p>If authorized, citizens elect delegates to represent their communities. Each House district elects one delegate, plus 14 at-large delegates for statewide representation.</p>',
                            'icon': 'fas fa-users'
                        },
                        {
                            'step_number': 3,
                            'title': 'Convention Convenes',
                            'date_range': 'Summer 2030',
                            'description': '<p>The elected delegates meet to discuss, debate, and potentially propose changes to Hawaiʻi\'s Constitution. All proceedings are public and transparent.</p>',
                            'icon': 'fas fa-gavel'
                        },
                        {
                            'step_number': 4,
                            'title': 'Ratification Vote',
                            'date_range': 'Fall 2030',
                            'description': '<p>Any proposed constitutional changes go back to the voters for final approval. Only changes approved by a majority of voters become part of the Constitution.</p>',
                            'icon': 'fas fa-check-square'
                        }
                    ]
                }
            },
            # Article XVII Block
            {
                'type': 'article_xvii',
                'value': {
                    'heading': 'Article XVII: The People\'s Constitutional Power',
                    'intro_text': '<p>Article XVII of Hawaiʻi\'s Constitution establishes the people\'s fundamental right to revise their government\'s founding document. This provision ensures that constitutional power ultimately rests with citizens, not politicians.</p>',
                    'constitutional_text': '<blockquote><p>"Revision of or amendments to this constitution may be proposed by constitutional convention or by the legislature. A constitutional convention may be called by a two-thirds vote of each house of the legislature or by a majority vote of all the electors in the State at a general election."</p><cite>Article XVII, Section 2, Hawaiʻi State Constitution</cite></blockquote>',
                    'explanation': '',  # Will use default explanation
                    'emphasis_quote': 'We, the people of Hawaii... reserve the right to control our destiny'
                }
            },
            # Delegate Info Block
            {
                'type': 'delegate_info',
                'value': {
                    'heading': 'Constitutional Convention Delegates',
                    'intro_text': '<p>If a ConCon is authorized, you\'ll elect delegates to represent your community\'s interests. These delegates will be your voice in shaping potential constitutional changes.</p>',
                    'selection_process': '',  # Will use defaults
                    'qualifications': '',     # Will use defaults
                    'representation': '',     # Will use defaults
                    'historical_examples': ''  # Will use defaults
                }
            },
            # Comparison Block
            {
                'type': 'comparison',
                'value': {
                    'heading': 'Hawaiʻi Then vs Now: Why ConCon Matters',
                    'intro_text': '<p>Hawaiʻi has changed dramatically since the last Constitutional Convention in 1978. Understanding these changes helps explain why a new ConCon might be relevant for addressing today\'s challenges.</p>',
                    'comparisons': [
                        {
                            'category': 'Population',
                            'then_value': '965,000 residents',
                            'now_value': '1.4 million residents',
                            'significance': 'A 45% population increase brings new challenges in housing, infrastructure, and representation that the 1978 Constitution may not fully address.'
                        },
                        {
                            'category': 'Housing Costs',
                            'then_value': 'Median home: $76,000',
                            'now_value': 'Median home: $800,000+',
                            'significance': 'Adjusted for inflation, housing costs have increased far beyond wage growth, creating an affordability crisis that may require constitutional solutions.'
                        },
                        {
                            'category': 'Technology',
                            'then_value': 'No internet, basic phones',
                            'now_value': 'Digital everything',
                            'significance': 'Digital privacy, online government services, and cyber security weren\'t constitutional concerns in 1978 but are critical issues today.'
                        },
                        {
                            'category': 'Climate Change',
                            'then_value': 'Not widely recognized',
                            'now_value': 'Existential threat',
                            'significance': 'Sea level rise, extreme weather, and environmental protection require stronger constitutional frameworks for long-term planning.'
                        }
                    ],
                    'conclusion_text': '<p><strong>The Constitutional Question:</strong> These changes don\'t automatically mean we need a new Constitutional Convention. But they do raise important questions: Does our 1978 Constitution adequately address today\'s challenges? Are there better ways to structure government for the 21st century?</p><p><strong>The 2028 vote gives you the power to decide.</strong></p>'
                }
            },
            # FAQ Block
            {
                'type': 'faq',
                'value': {
                    'heading': 'Frequently Asked Questions',
                    'faq_items': [
                        {
                            'question': 'What exactly is a Constitutional Convention?',
                            'answer': '<p>A Constitutional Convention (ConCon) is a gathering of elected delegates who review and potentially revise Hawaii\'s State Constitution. It\'s one of two ways the Constitution can be changed - the other being through the legislature.</p>'
                        },
                        {
                            'question': 'How does the "blank vote" rule work?',
                            'answer': '<p>For a ConCon to be authorized, "Yes" votes must exceed both "No" votes AND blank or invalid votes combined. This means leaving the question blank effectively counts as a "No" vote.</p>'
                        },
                        {
                            'question': 'Who can become a delegate?',
                            'answer': '<p>Any U.S. citizen who is at least 18 years old and a registered Hawaii voter can run for delegate. No special qualifications are required - delegates come from all walks of life.</p>'
                        },
                        {
                            'question': 'What issues might a 2030 ConCon address?',
                            'answer': '<p>Potential topics could include housing affordability, government transparency, environmental protection, Native Hawaiian rights, campaign finance, and updating the Constitution for the digital age. Delegates decide what to discuss.</p>'
                        },
                        {
                            'question': 'Would any changes be automatic?',
                            'answer': '<p>No. Any proposed constitutional changes must be approved by voters in a separate ratification election. The ConCon can only propose changes - the people have the final say.</p>'
                        }
                    ]
                }
            },
            # Contact Block
            {
                'type': 'contact',
                'value': {
                    'heading': 'Learn More & Get Involved',
                    'description': 'The Hawaii Institute for Public Affairs (HIPA) is committed to providing nonpartisan, factual information about the Constitutional Convention process. We believe informed citizens make better decisions for Hawaii\'s future.',
                    'email': 'concon@hipaonline.org'
                }
            }
        ]

        # Update page content
        page.content = default_content
        page.save()
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully populated ConConExplainer page: {page.title}')
        )
        self.stdout.write(f'Page URL: {page.url}')
        self.stdout.write(f'Admin edit URL: /admin/pages/{page.id}/edit/')