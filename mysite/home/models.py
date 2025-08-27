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
