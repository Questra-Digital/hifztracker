# Design Guidelines: The Quran Group Website

## Design Approach
**Reference-Based**: Drawing inspiration from Islamic Relief, Charity: Water, and Khan Academy - combining charity credibility with educational warmth. Islamic aesthetic principles with modern web design.

## Core Design Principles
- **Trust & Transparency**: Clean, professional layouts that inspire confidence for donations
- **Impact-Focused**: Prominent display of statistics (student/teacher counts)
- **Welcoming**: Accessible design that encourages participation and learning
- **Respectful**: Dignified presentation befitting religious education

## Typography System
**Primary Font**: Poppins (Google Fonts) - clean, modern, excellent readability
**Arabic/Urdu Support**: Noto Naskh Arabic for any Arabic text

**Hierarchy**:
- Hero Headlines: text-5xl md:text-6xl lg:text-7xl font-bold
- Section Headers: text-3xl md:text-4xl lg:text-5xl font-semibold
- Subsections: text-xl md:text-2xl font-medium
- Body Text: text-base md:text-lg leading-relaxed
- Captions/Stats: text-sm uppercase tracking-wide

## Layout System
**Spacing Units**: Tailwind units of 4, 6, 8, 12, 16, 20, 24
- Section padding: py-16 md:py-24 lg:py-32
- Component spacing: space-y-8 md:space-y-12
- Container: max-w-7xl mx-auto px-6

**Grid Strategy**:
- Statistics: 2-column (mobile) to 4-column (desktop) for impact metrics
- Features: 1-column to 3-column grid for programs/initiatives
- Testimonials: 1-column to 2-column for student/volunteer stories

## Page-Specific Layouts

### Home Page
**Hero Section** (80vh):
- Large hero image showing students/teachers in learning environment
- Overlay with backdrop-blur for text/CTA buttons
- Headline: "Empowering Communities Through Quranic Education"
- Dual CTA: "Start Learning" + "Support Our Mission"

**Impact Statistics Section**:
- 4-column grid (stacked mobile): Student Count, Teacher Count, Volunteers, Communities Served
- Large animated numbers with counters
- Icons above each stat
- Subtle geometric Islamic pattern background

**Programs/Initiatives**: 3-column feature grid
**Recent Success Stories**: 2-column testimonial cards
**Call-to-Action Banner**: Full-width with donation appeal

### About Us Page
- Hero: Medium-height image (50vh) with mission statement overlay
- Timeline/History section with vertical progression
- Team/Leadership grid (3-4 columns)
- Values cards with icons
- Impact metrics repeated
- Vision statement banner

### Donate Page
**Multi-Column Strategy**:
- 2-column layout: Donation form (left 60%) + Impact sidebar (right 40%)
- Suggested amounts in 3-column grid within form
- Transparency section: "Where Your Donation Goes" pie chart/breakdown

**Form Enhancement**:
- Recurring donation toggle
- Dedication options
- Payment method icons
- Trust badges (secure donation, registered charity)
- Recent donors ticker (anonymized)

### Volunteers Page
- Hero: Image of volunteers in action with CTA
- Benefits grid (3-column): Why volunteer, impact, community
- Volunteer roles cards (2-column): Different opportunities
- Application form section (single column, max-w-3xl)
- Current volunteer testimonials (2-column)
- FAQ accordion section

## Component Library

**Navigation**:
- Sticky header with logo left, menu center, "Donate" CTA button right
- Mobile: Hamburger menu with slide-in drawer

**Cards**:
- Elevated style with subtle shadow (shadow-lg)
- Rounded corners (rounded-xl)
- Hover lift effect (hover:-translate-y-1)

**Buttons**:
- Primary: Large (px-8 py-4), rounded-full, font-semibold
- Secondary: Outline style with same dimensions
- Backdrop blur for buttons on images

**Stats Counters**:
- Large number display (text-5xl font-bold)
- Animated count-up on scroll into view
- Label below in smaller text
- Icon or decorative element above

**Footer**:
- 4-column layout: About, Quick Links, Contact, Newsletter
- Social media icons
- Registration/charity numbers
- Copyright and legal links

## Images Strategy

**Required Images**:
1. **Home Hero**: Classroom scene with students studying Quran (1920x1080)
2. **About Hero**: Community gathering or teaching moment (1920x800)
3. **Donate Page**: Impactful image showing educational materials/students (1200x800)
4. **Volunteers Hero**: Group of volunteers working together (1920x800)
5. **Section Images**: 3-4 supporting images for testimonials/features (600x400)

**Image Treatment**:
- Warm, authentic photography
- Overlay gradient for text readability
- Rounded corners on content images (rounded-2xl)

## Visual Elements
- Subtle geometric Islamic patterns as section backgrounds (low opacity)
- Decorative borders using simple geometric shapes
- Gradient overlays on hero images (dark to transparent)
- Icons from Heroicons for UI elements
- Custom decorative dividers between sections

## Accessibility
- High contrast text on all backgrounds
- Focus states on all interactive elements
- Semantic HTML structure
- Alt text for all images
- Keyboard navigation support

## PWA Considerations
- App icon: Square version of logo (512x512)
- Splash screens with logo centered
- Offline page with essential contact info
- Install prompt integration on home page

This design creates a trustworthy, modern presence that honors Islamic education traditions while encouraging engagement and donations.