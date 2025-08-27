from django.core.management.base import BaseCommand
from home.models import HomePage


class Command(BaseCommand):
    help = 'Populate the HomePage with default ConCon content'

    def handle(self, *args, **options):
        try:
            # Get the first HomePage (there should only be one)
            homepage = HomePage.objects.first()
            
            if not homepage:
                self.stdout.write(
                    self.style.ERROR('No HomePage found. Please create one through Wagtail admin first.')
                )
                return
            
            # Check if homepage already has content
            if homepage.content:
                self.stdout.write(
                    self.style.WARNING(f'HomePage already has {len(homepage.content)} content blocks.')
                )
                user_input = input('Do you want to replace the existing content? (y/N): ')
                if user_input.lower() != 'y':
                    self.stdout.write(self.style.SUCCESS('Operation cancelled.'))
                    return
            
            # Create the default ConCon content
            default_content = [
                # Hero Block
                {
                    'type': 'hero',
                    'value': {
                        'headline': '2028: Hawaiʻi\'s Constitutional Crossroads',
                        'subtext': 'Learn about the November 7, 2028 Constitutional Convention vote and make an informed decision about Hawaiʻi\'s future.',
                        'cta_primary_text': 'Learn About ConCon',
                        'cta_primary_link': '#what-is-concon',
                        'cta_secondary_text': '2028 Ballot Info',
                        'cta_secondary_link': '#ballot-2028',
                    }
                },
                # Info Cards Block
                {
                    'type': 'info_cards',
                    'value': {
                        'heading': 'Key Information About ConCon 2028',
                        'cards': [
                            {
                                'title': '2028 Decision',
                                'description': 'On November 7, 2028, Hawaiʻi voters will decide whether to call a Constitutional Convention. Learn about the ballot question and how your vote counts.',
                                'icon': 'fas fa-calendar-check',
                                'link_text': 'Learn More',
                                'link_url': '#faq'
                            },
                            {
                                'title': 'What is a ConCon?',
                                'description': 'A Constitutional Convention empowers "the People of Hawaiʻi—not politicians—to directly revise and improve Hawaiʻi\'s constitution."',
                                'icon': 'fas fa-gavel',
                                'link_text': 'Learn More',
                                'link_url': '#faq'
                            },
                            {
                                'title': 'Historical Impact',
                                'description': 'The 1978 ConCon brought transformative changes: Hawaiian as official language, privacy rights, environmental protections, and the Office of Hawaiian Affairs.',
                                'icon': 'fas fa-landmark',
                                'link_text': 'Learn More',
                                'link_url': '#faq'
                            },
                            {
                                'title': 'Timeline',
                                'description': 'If approved, the 2030 convention process includes delegate elections, constitutional deliberations, and final ratification by voters.',
                                'icon': 'fas fa-clock',
                                'link_text': 'Learn More',
                                'link_url': '#faq'
                            }
                        ]
                    }
                },
                # FAQ Block
                {
                    'type': 'faq',
                    'value': {
                        'heading': 'Frequently Asked Questions',
                        'faq_items': [
                            {
                                'question': 'How does the blank vote rule work for the ConCon question?',
                                'answer': '<p>For the ConCon ballot question to pass, YES votes must exceed both NO votes AND blank votes combined. This means if you don\'t vote on the ConCon question, your blank vote effectively counts as a NO vote.</p>'
                            },
                            {
                                'question': 'What would delegates do at a Constitutional Convention?',
                                'answer': '<p>Delegates would review Hawaiʻi\'s constitution and propose amendments or revisions. Any changes must be approved by voters in a separate ratification election. Delegates are elected by district, not appointed by politicians.</p>'
                            },
                            {
                                'question': 'What issues might a 2030 ConCon address?',
                                'answer': '<p>Potential topics include housing affordability, government accountability, climate change adaptation, Native Hawaiian issues, and modernizing government structure. The specific agenda would be determined by elected delegates.</p>'
                            },
                            {
                                'question': 'What were the major achievements of the 1978 ConCon?',
                                'answer': '<p>The 1978 Constitutional Convention created lasting changes including: making Hawaiian an official state language, establishing strong privacy rights, creating environmental protections, founding the Office of Hawaiian Affairs (OHA), and establishing the Campaign Spending Commission.</p>'
                            },
                            {
                                'question': 'When would the ConCon take place if approved?',
                                'answer': '<p>If voters approve the ConCon question in November 2028, delegates would be elected in May 2030, the convention would meet from June-August 2030, and any proposed changes would go to voters for final approval in November 2030.</p>'
                            }
                        ]
                    }
                },
                # Contact Block
                {
                    'type': 'contact',
                    'value': {
                        'heading': 'Get Involved',
                        'description': 'Join HIPA\'s educational mission to promote constitutional literacy and informed civic participation. Contact us to learn more about ConCon educational events and resources.',
                        'email': 'concon@hipaonline.org'
                    }
                }
            ]
            
            # Update the homepage content
            homepage.content = default_content
            
            # Save the homepage
            homepage.save()
            
            self.stdout.write(
                self.style.SUCCESS(
                    f'Successfully populated HomePage with {len(default_content)} content blocks:\n'
                    f'  - Hero Section\n'
                    f'  - Info Cards (4 cards)\n' 
                    f'  - FAQ Section (5 questions)\n'
                    f'  - Contact Section\n'
                    f'\nThe homepage should now display content at http://127.0.0.1:8000/'
                )
            )
            
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Error populating homepage: {str(e)}')
            )