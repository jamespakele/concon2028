from django.db import models

from wagtail.models import Page
from wagtail.fields import StreamField
from wagtail.admin.panels import FieldPanel
from wagtail import blocks
from wagtail.images.blocks import ImageChooserBlock


class HeroBlock(blocks.StructBlock):
    """Hero section with headline, subtext, and call-to-action buttons."""
    headline = blocks.CharBlock(
        max_length=100, 
        required=False,
        help_text="Main headline for the hero section. Leave blank to use default: '2028: Hawaiʻi's Constitutional Crossroads'",
        label="Headline"
    )
    subtext = blocks.TextBlock(
        required=False,
        help_text="Supporting text below headline. Leave blank to use default ConCon information.",
        label="Subtitle/Description"
    )
    cta_primary_text = blocks.CharBlock(
        max_length=50, 
        required=False,
        help_text="Text for primary call-to-action button. Default: 'Learn About ConCon'",
        label="Primary Button Text"
    )
    cta_primary_link = blocks.URLBlock(
        required=False,
        help_text="URL for primary button. Use '#section-id' for page anchors or full URLs for external links.",
        label="Primary Button Link"
    )
    cta_secondary_text = blocks.CharBlock(
        max_length=50, 
        required=False, 
        help_text="Text for secondary call-to-action button. Default: '2028 Ballot Info'",
        label="Secondary Button Text"
    )
    cta_secondary_link = blocks.URLBlock(
        required=False, 
        help_text="URL for secondary button. Use '#section-id' for page anchors.",
        label="Secondary Button Link"
    )
    background_image = ImageChooserBlock(
        required=False, 
        help_text="Optional background image. Should be high resolution (1920x1080 or larger) with Hawaii themes."
    )
    
    class Meta:
        template = "blocks/hero_block.html"
        icon = "image"
        label = "Hero Section"


class InfoCardBlock(blocks.StructBlock):
    """Individual information card with ConCon-specific content."""
    title = blocks.CharBlock(
        max_length=60,
        required=False,
        help_text="Card title. Leave blank to use position-based defaults (2028 Decision, What is a ConCon?, etc.)",
        label="Card Title"
    )
    description = blocks.TextBlock(
        required=False,
        help_text="Card description. Leave blank to use ConCon-specific default content based on card position.",
        label="Description"
    )
    icon = blocks.CharBlock(
        max_length=50, 
        required=False,
        help_text="FontAwesome icon class (e.g., 'fas fa-calendar', 'fas fa-gavel'). Default: 'fas fa-info-circle'",
        label="Icon Class"
    )
    link_text = blocks.CharBlock(
        max_length=30, 
        required=False,
        help_text="Text for the card's action link. Default: 'Learn More'",
        label="Link Text"
    )
    link_url = blocks.URLBlock(
        required=False,
        help_text="URL for the card's action link. Use '#section-id' for page anchors. Default: '#faq'",
        label="Link URL"
    )
    
    class Meta:
        template = "blocks/info_card.html"
        icon = "doc-full"
        label = "Info Card"


class InfoCardsBlock(blocks.StructBlock):
    """Collection of information cards for key ConCon topics."""
    heading = blocks.CharBlock(
        max_length=80, 
        required=False, 
        help_text="Section heading. Leave blank to use default: 'Key Information'",
        label="Section Heading"
    )
    cards = blocks.ListBlock(
        InfoCardBlock(), 
        min_num=1, 
        max_num=4,
        help_text="Add 1-4 information cards. Position determines default content (1st=2028 Decision, 2nd=What is ConCon, 3rd=Historical Impact, 4th=Timeline)"
    )
    
    class Meta:
        template = "blocks/info_cards_block.html"
        icon = "list-ul"
        label = "Info Cards Section"


class FAQItemBlock(blocks.StructBlock):
    """Individual FAQ item about Constitutional Convention."""
    question = blocks.CharBlock(
        max_length=200,
        help_text="The question voters might ask about ConCon process (max 200 characters)",
        label="Question"
    )
    answer = blocks.RichTextBlock(
        help_text="Clear, factual answer. Can include links and formatting. Keep educational and nonpartisan.",
        label="Answer"
    )
    
    class Meta:
        template = "blocks/faq_item.html"
        icon = "help"
        label = "FAQ Item"


class FAQBlock(blocks.StructBlock):
    """FAQ section with ConCon-specific questions."""
    heading = blocks.CharBlock(
        max_length=80, 
        required=False,
        help_text="Section heading. Leave blank to use default: 'Frequently Asked Questions'",
        label="Section Heading"
    )
    faq_items = blocks.ListBlock(
        FAQItemBlock(), 
        min_num=0, 
        max_num=10,
        help_text="Add FAQ items. Leave empty to show default ConCon questions (blank vote rule, delegates, potential issues)"
    )
    
    class Meta:
        template = "blocks/faq_block.html"
        icon = "help"
        label = "FAQ Section"


class ContactBlock(blocks.StructBlock):
    """Contact/engagement section for HIPA outreach."""
    heading = blocks.CharBlock(
        max_length=80, 
        required=False,
        help_text="Section heading. Leave blank to use default: 'Get Involved'",
        label="Section Heading"
    )
    description = blocks.TextBlock(
        required=False,
        help_text="Description text about HIPA's mission. Leave blank to use default HIPA/ConCon information.",
        label="Description"
    )
    email = blocks.EmailBlock(
        required=False,
        help_text="Contact email address. Leave blank to use default: concon@hipaonline.org",
        label="Contact Email"
    )
    
    class Meta:
        template = "blocks/contact_block.html"
        icon = "mail"
        label = "Contact Section"


class HomePage(Page):
    content = StreamField([
        ('hero', HeroBlock()),
        ('info_cards', InfoCardsBlock()),
        ('faq', FAQBlock()),
        ('contact', ContactBlock()),
    ], blank=True, use_json_field=True, help_text="Add content blocks to build your ConCon educational page. Recommended order: Hero → Info Cards → FAQ → Contact")
    
    content_panels = Page.content_panels + [
        FieldPanel('content', heading="Page Content", help_text="Build your ConCon educational page with these content blocks. All fields have intelligent defaults - you can leave most fields blank to use ConCon-specific content."),
    ]
    
    class Meta:
        verbose_name = "ConCon Homepage"
        verbose_name_plural = "ConCon Homepages"


class ProcessStepBlock(blocks.StructBlock):
    """Individual step in the Constitutional Convention process."""
    step_number = blocks.IntegerBlock(
        min_value=1,
        max_value=10,
        help_text="Step number in the process (1, 2, 3, etc.)"
    )
    title = blocks.CharBlock(
        max_length=100,
        help_text="Title of this step (e.g., '2028 Authorization Vote', 'Delegate Election')"
    )
    date_range = blocks.CharBlock(
        max_length=50,
        required=False,
        help_text="When this step occurs (e.g., 'November 2028', 'Spring 2030')"
    )
    description = blocks.RichTextBlock(
        help_text="Detailed explanation of what happens in this step"
    )
    icon = blocks.CharBlock(
        max_length=50,
        required=False,
        default="fas fa-check-circle",
        help_text="FontAwesome icon for this step"
    )
    
    class Meta:
        template = "blocks/process_step.html"
        icon = "list-ol"
        label = "Process Step"


class ProcessStepsBlock(blocks.StructBlock):
    """Complete ConCon process visualization with timeline."""
    heading = blocks.CharBlock(
        max_length=100,
        default="How the Constitutional Convention Process Works",
        help_text="Section heading"
    )
    intro_text = blocks.RichTextBlock(
        required=False,
        help_text="Introduction explaining the overall process"
    )
    steps = blocks.ListBlock(
        ProcessStepBlock(),
        min_num=3,
        max_num=8,
        help_text="Add steps in chronological order"
    )
    
    class Meta:
        template = "blocks/process_steps_block.html"
        icon = "list-ol"
        label = "ConCon Process Steps"


class ArticleXVIIBlock(blocks.StructBlock):
    """Article XVII constitutional explanation."""
    heading = blocks.CharBlock(
        max_length=100,
        default="Article XVII: The People's Constitutional Power",
        help_text="Section heading"
    )
    intro_text = blocks.RichTextBlock(
        required=False,
        help_text="Introduction to Article XVII and its significance"
    )
    constitutional_text = blocks.RichTextBlock(
        required=False,
        help_text="Key excerpts from Article XVII (will use defaults if empty)"
    )
    explanation = blocks.RichTextBlock(
        required=False,
        help_text="Plain-language explanation of what this means for citizens"
    )
    emphasis_quote = blocks.CharBlock(
        max_length=200,
        required=False,
        default="We, the people of Hawaii... reserve the right to control our destiny",
        help_text="Key quote to emphasize citizen empowerment"
    )
    
    class Meta:
        template = "blocks/article_xvii_block.html"
        icon = "doc-full"
        label = "Article XVII Explanation"


class DelegateInfoBlock(blocks.StructBlock):
    """Information about ConCon delegates."""
    heading = blocks.CharBlock(
        max_length=100,
        default="Constitutional Convention Delegates",
        help_text="Section heading"
    )
    intro_text = blocks.RichTextBlock(
        required=False,
        help_text="Introduction to delegates and their role"
    )
    selection_process = blocks.RichTextBlock(
        required=False,
        help_text="How delegates are selected and elected"
    )
    qualifications = blocks.RichTextBlock(
        required=False,
        help_text="Who can become a delegate and what they do"
    )
    representation = blocks.RichTextBlock(
        required=False,
        help_text="How districts and representation work"
    )
    historical_examples = blocks.RichTextBlock(
        required=False,
        help_text="Examples of notable 1978 delegates"
    )
    
    class Meta:
        template = "blocks/delegate_info_block.html"
        icon = "group"
        label = "Delegate Information"


class ComparisonItemBlock(blocks.StructBlock):
    """Individual comparison point between 1978 and now."""
    category = blocks.CharBlock(
        max_length=50,
        help_text="What's being compared (e.g., 'Population', 'Technology', 'Housing')"
    )
    then_value = blocks.CharBlock(
        max_length=100,
        help_text="Value or description for 1978"
    )
    now_value = blocks.CharBlock(
        max_length=100,
        help_text="Value or description for 2025/current"
    )
    significance = blocks.TextBlock(
        required=False,
        help_text="Why this change matters for a potential ConCon"
    )
    
    class Meta:
        template = "blocks/comparison_item.html"
        icon = "arrow-right"
        label = "Comparison Point"


class ComparisonBlock(blocks.StructBlock):
    """Then vs Now comparison section."""
    heading = blocks.CharBlock(
        max_length=100,
        default="Hawaiʻi Then vs Now: Why ConCon Matters",
        help_text="Section heading"
    )
    intro_text = blocks.RichTextBlock(
        required=False,
        help_text="Introduction explaining why this comparison is relevant"
    )
    comparisons = blocks.ListBlock(
        ComparisonItemBlock(),
        min_num=3,
        max_num=8,
        help_text="Add comparison points to show how Hawaii has changed"
    )
    conclusion_text = blocks.RichTextBlock(
        required=False,
        help_text="Concluding thoughts about what these changes mean"
    )
    
    class Meta:
        template = "blocks/comparison_block.html"
        icon = "arrows-alt-h"
        label = "Then vs Now Comparison"


class ConConExplainerPage(Page):
    """Dedicated page explaining what a Constitutional Convention is."""
    
    content = StreamField([
        ('process_steps', ProcessStepsBlock()),
        ('article_xvii', ArticleXVIIBlock()),
        ('delegate_info', DelegateInfoBlock()),
        ('comparison', ComparisonBlock()),
        ('faq', FAQBlock()),
        ('contact', ContactBlock()),
    ], blank=True, use_json_field=True, help_text="Educational content explaining the Constitutional Convention process")
    
    content_panels = Page.content_panels + [
        FieldPanel('content', heading="Educational Content"),
    ]
    
    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request, *args, **kwargs)
        
        # Add breadcrumb navigation
        context['breadcrumbs'] = [
            {'title': 'Home', 'url': '/'},
            {'title': 'What is a ConCon?', 'url': self.url}
        ]
        
        # SEO defaults
        if not self.search_description:
            context['meta_description'] = ("Learn what a Constitutional Convention (ConCon) is, how the process works, "
                                         "and why Hawaiʻi's 2028 ConCon vote matters. Comprehensive guide to Article XVII "
                                         "and the constitutional revision process.")
        else:
            context['meta_description'] = self.search_description
        
        return context
    
    class Meta:
        verbose_name = "ConCon Explainer Page"
        verbose_name_plural = "ConCon Explainer Pages"
