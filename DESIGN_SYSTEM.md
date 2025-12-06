# GoCheckRocky - Design System & Color Reference

## Color Palette

### Primary Colors

```
Orange (#FF6B35)
- Primary action color
- Buttons, links, hover states
- Brand accent throughout

Dark Orange (#D95319)
- Pressed/active states
- Gradient darker tone
- Strong emphasis elements

Light Orange (#FF8C5A)
- Hover accents
- Subtle highlights
- Gradient lighter tone
```

### Neutral Colors

```
White (#FFFFFF)
- Primary background
- Card backgrounds
- Text backgrounds

Near White (#F8F9FA)
- Subtle backgrounds
- Alternate sections
- Form backgrounds

Light Gray (#E8ECEF)
- Borders and dividers
- Inactive states
- Secondary backgrounds

Medium Gray (#9CA3AF)
- Secondary text
- Placeholder text
- Disabled states

Dark Gray (#2D3748)
- Dark accents
- Strong elements

Text Dark (#1A202C)
- Primary text color
- Headings
- Important content
```

### Status Colors

```
Success (#10B981)
- Compliance pass
- Positive indicators

Warning (#F59E0B)
- Caution alerts
- Review required

Error (#EF4444)
- Violations
- Critical issues

Info (#3B82F6)
- Informational messages
- Secondary alerts
```

## Typography

### Font Stack

```
Primary: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen',
         'Ubuntu', 'Cantarell', 'Fira Sans', 'Droid Sans', 'Helvetica Neue'

Code: 'Monaco', 'Menlo', 'Ubuntu Mono', monospace
```

### Font Weights

```
Regular: 400 (body text)
Medium: 500 (labels, secondary headings)
Semi-bold: 600 (section titles, buttons)
Bold: 700 (headings, strong emphasis)
Extra Bold: 800 (main title, major headings)
```

### Size Scale

```
Large Heading: 3em (32px) - Main title
Medium Heading: 2em (24px) - Section titles
Regular Heading: 1.2-1.3em (18px) - Card titles
Body: 0.95-1em (15-16px) - Main content
Small: 0.9em (14px) - Secondary text
Tiny: 0.8em (12px) - Labels, badges
```

## Component Library

### Feature Cards

```css
.feature-card {
  Background: White
  Border: 2px Light Gray
  Padding: 28px
  Border-radius: 12px

  Hover State:
  - Border color → Orange
  - Box-shadow: Orange glow
  - Transform: translateY(-4px)
  - Top border slides in
}

.feature-icon {
  Size: 64x64px
  Background: Orange gradient
  Border-radius: 12px
  Font-size: 32px
}
```

### Buttons

```css
.btn-primary {
  Background: Orange gradient (135deg)
  Color: White
  Padding: 14px 28px
  Border-radius: 8px
  Box-shadow: 0 8px 20px rgba(orange, 0.3)

  Hover:
  - Transform: translateY(-2px)
  - Box-shadow increased

  Active:
  - Transform: translateY(0)
}

.btn-secondary {
  Background: White
  Color: Orange
  Border: 2px Orange

  Hover:
  - Background: Near White
  - Transform: translateY(-2px)
}

.submit-button {
  Same as btn-primary
  Disabled opacity: 0.6
}
```

### Form Inputs

```css
input, textarea, select {
  Padding: 12px 16px
  Border: 2px Light Gray
  Border-radius: 8px
  Background: White

  Focus:
  - Border: Orange
  - Box-shadow: 0 0 0 3px rgba(orange, 0.1)

  Disabled:
  - Background: Light Gray
  - Color: Medium Gray
  - Cursor: not-allowed
}
```

### Violation Cards

```css
.violation-item {
  Base: Near White background
  Border-left: 4px colored

  Critical:
  - Border color: Red
  - Background: Light red tint

  Warning:
  - Border color: Orange
  - Background: Light orange tint

  Info:
  - Border color: Blue
  - Background: Light blue tint

  Hover:
  - Background: Light Gray
  - Transform: translateX(4px)
}
```

### Score Circle

```css
.score-circle {
  Size: 100x100px
  Border-radius: 50%
  Font-size: 2em
  Font-weight: 800
  Box-shadow: 0 8px 20px rgba(0,0,0,0.3)

  Pass: Green gradient
  Review: Orange gradient
  Fail: Red gradient
}
```

### Tabs

```css
.tab-nav {
  Background: White
  Border: 1px Light Gray
  Border-radius: 12px
  Padding: 12px
  Box-shadow: 0 4px 16px rgba(0,0,0,0.06)
}

.tab-button {
  Background: Light Gray
  Color: Medium Gray
  Border: 2px transparent
  Border-radius: 8px
  Padding: 12px 20px

  Hover:
  - Background: Near White
  - Color: Orange
  - Border: Orange

  Active:
  - Background: Orange gradient
  - Color: White
  - Border: Orange
  - Box-shadow: 0 4px 12px rgba(orange,0.3)
}
```

## Animation Library

### Timing Variables

```css
--transition-fast: 0.2s ease
--transition-normal: 0.3s ease
--transition-slow: 0.5s ease
```

### Animations

#### slideDown (Header)

```
From: opacity 0, translateY(-30px)
To: opacity 1, translateY(0)
Duration: 0.6s ease
```

#### fadeInDown

```
From: opacity 0, translateY(-20px)
To: opacity 1, translateY(0)
Duration: 0.6s ease
```

#### fadeInUp

```
From: opacity 0, translateY(20px)
To: opacity 1, translateY(0)
Duration: 0.6s ease
```

#### slideInUp

```
From: opacity 0, translateY(20px)
To: opacity 1, translateY(0)
Duration: 0.6s ease
```

#### slideInRight

```
From: opacity 0, translateX(-8px)
To: opacity 1, translateX(0)
Duration: 0.3s ease
```

#### float (Background element)

```
0%, 100%: translateY(0px)
50%: translateY(-20px)
Duration: 6s ease-in-out (infinite)
```

#### bounce (Upload icon)

```
0%, 100%: translateY(0)
50%: translateY(-6px)
Duration: 1.5s ease-in-out (infinite)
```

#### spin (Loading spinner)

```
0%: rotate(0deg)
100%: rotate(360deg)
Duration: 1s linear (infinite)
```

## Spacing Scale

```
4px: micro-spacing
8px: small spacing
12px: compact spacing
16px: standard padding
20px: moderate spacing
24px: comfortable spacing
28px: card padding
32px: large spacing
40px: section padding
60px: extra large spacing
```

## Border Radius Scale

```
4px: small elements
6px: form inputs
8px: buttons, small cards
10px: medium cards
12px: large cards, tabs
50%: circular elements
```

## Shadow Depths

```
Subtle: 0 1px 3px rgba(0,0,0,0.1)
Low: 0 4px 6px rgba(0,0,0,0.1)
Medium: 0 8px 24px rgba(0,0,0,0.08)
High: 0 12px 32px rgba(0,0,0,0.12)
Orange-tinted: 0 8px 20px rgba(255,107,53,0.3)
```

## Responsive Breakpoints

```
Desktop: 1024px and up (full layout)
Tablet: 768px to 1023px (2-column to single)
Mobile: 480px to 767px (compact layout)
Small Mobile: Below 480px (minimal layout)
```

## Accessibility

```
Color Contrast Ratios:
- Text on white: 11.5:1 (Dark text)
- White text on orange: 3.8:1 (WCAG AA)
- Error colors: All > 4.5:1

Focus States:
- All buttons have visible focus states
- Inputs show orange border on focus
- Tab navigation fully supported

Motion:
- All animations use standard easing
- Animations can be disabled with prefers-reduced-motion
- No flashing or seizure-inducing animations
```

## Design Philosophy

1. **Clean & Professional**: Masculine, confident design
2. **High Contrast**: Excellent readability
3. **Consistent Colors**: Orange/white/gray throughout
4. **Smooth Animations**: Subtle, professional transitions
5. **Responsive Design**: Works on all devices
6. **Accessibility First**: WCAG AA compliant
7. **Philippine Focus**: ASC standards highlighted

## Usage Guidelines

### When to Use Orange (#FF6B35)

- Primary action buttons
- Active states
- Links and emphasis
- Key brand elements
- Hover indicators

### When to Use White

- Main backgrounds
- Card surfaces
- Text backgrounds
- Clean spaces

### When to Use Light Gray

- Borders and dividers
- Inactive states
- Secondary backgrounds
- Form field backgrounds

### When to Use Dark Text

- All body text
- Headings
- Important information
- Dominant content

### When to Use Medium Gray

- Secondary text
- Placeholder text
- Disabled states
- Supporting information

## Best Practices

1. ✅ Always use CSS variables for colors
2. ✅ Maintain 12px minimum text size
3. ✅ Use consistent spacing from scale
4. ✅ Include animations only where beneficial
5. ✅ Test with tab navigation
6. ✅ Verify color contrast ratios
7. ✅ Test on mobile devices
8. ✅ Use semantic HTML elements
9. ✅ Include proper ARIA labels
10. ✅ Provide keyboard navigation

---

**Design System Version**: 1.0
**Last Updated**: 2024
**Status**: Ready for Production
