# GoCheckRocky - Quick Reference Card

## 🎨 Color Codes

### Primary Colors

```
Orange Primary:        #FF6B35
Orange Dark:           #D95319
Orange Light:          #FF8C5A
White:                 #FFFFFF
```

### Background Colors

```
Near White:            #F8F9FA
Light Gray:            #E8ECEF
```

### Text Colors

```
Dark Text:             #1A202C
Medium Gray:           #9CA3AF
```

### Status Colors

```
Success:               #10B981
Warning:               #F59E0B
Error:                 #EF4444
Info:                  #3B82F6
```

## 📦 CSS Classes Quick Lookup

| Class                      | Purpose            | Colors                          |
| -------------------------- | ------------------ | ------------------------------- |
| `.app`                     | Main container     | Near white bg                   |
| `.app-header`              | Header section     | White bg, orange border         |
| `.feature-card`            | Feature cards      | White bg, gray border           |
| `.feature-icon`            | Feature icons      | Orange gradient bg              |
| `.tab-nav`                 | Tab navigation     | White bg                        |
| `.tab-button.active`       | Active tab         | Orange gradient                 |
| `.btn-primary`             | Primary button     | Orange gradient                 |
| `.btn-secondary`           | Secondary button   | White, orange border            |
| `.submit-button`           | Submit button      | Orange gradient                 |
| `.violation-item`          | Violation display  | Near white, colored border      |
| `.violation-item.critical` | Critical violation | Red border, red bg tint         |
| `.violation-item.warning`  | Warning violation  | Orange border, orange bg tint   |
| `.violation-item.info`     | Info violation     | Blue border, blue bg tint       |
| `.score-circle`            | Score display      | Gradient (pass/review/fail)     |
| `.score-circle.pass`       | Passing score      | Green gradient                  |
| `.score-circle.review`     | Review needed      | Orange gradient                 |
| `.score-circle.fail`       | Failed score       | Red gradient                    |
| `.analytics-card`          | Analytics metric   | White bg, orange text           |
| `.stat-card`               | Statistic card     | Orange gradient bg              |
| `.upload-zone`             | File upload area   | White with dashed orange border |
| `.spinner`                 | Loading indicator  | Gray border, orange top         |
| `.error-banner`            | Error message      | Light red bg, red border        |
| `.success-banner`          | Success message    | Light green bg, green border    |
| `.warning-banner`          | Warning message    | Light yellow bg, yellow border  |

## 🎬 Animations

```css
/* Header animations */
@keyframes slideDown         /* Header entrance */
@keyframes float             /* Background decoration */

/* Content animations */
@keyframes fadeInDown        /* Top-down entrance */
@keyframes fadeInUp          /* Bottom-up entrance */
@keyframes slideInUp         /* Slide up entrance */
@keyframes slideInRight      /* Slide right entrance */

/* Loading animations */
@keyframes spin              /* Spinner rotation */
@keyframes bounce; /* Upload icon bounce */
```

## 📐 Spacing Scale

```
4px  - micro
8px  - small
12px - compact
16px - standard
20px - moderate
24px - comfortable
28px - card padding
32px - large
40px - section
60px - extra large
```

## 🔤 Font Sizes

```
32px (2em)   - Main title
24px (1.8em) - Section heading
20px (1.3em) - Card title
18px (1.2em) - Subheading
16px (1em)   - Body text
15px (0.95em)- Default body
14px (0.9em) - Secondary
12px (0.8em) - Labels
```

## 🎯 Common Components

### Orange Gradient Button

```html
<button className="btn-primary">Action</button>
```

### Feature Card

```html
<div className="feature-card">
  <div className="feature-icon">🏛️</div>
  <h3>Title</h3>
  <p>Description</p>
</div>
```

### Violation Card

```html
<div className="violation-item warning">
  <span className="violation-severity warning">WARNING</span>
  <div className="violation-text">Issue Title</div>
  <div className="violation-description">Description</div>
  <div className="violation-fix">Suggested Fix</div>
</div>
```

### Tab Navigation

```html
<nav className="tab-nav">
  <button className="tab-button active">Tab 1</button>
  <button className="tab-button">Tab 2</button>
</nav>
```

### Score Circle

```html
<div className="score-circle pass">95</div>
```

### Loading State

```html
<div className="loader">
  <div className="spinner"></div>
  <div className="loader-text">Checking...</div>
</div>
```

## 🎨 Design Patterns

### Hover Effects

```css
Transform: translateY(-2px)    /* Lift on hover */
Box-shadow: Enhanced           /* Shadow increase */
Color: var(--primary-orange)   /* Color change */
Border: var(--primary-orange)  /* Border highlight */
```

### Active States

```css
Background: Orange gradient    /* Full color */
Color: White                   /* Contrast text */
Box-shadow: Strong             /* Prominent shadow */
```

### Disabled States

```css
Opacity: 0.6                   /* Reduced visibility */
Cursor: not-allowed            /* Indicate disabled */
Pointer-events: none           /* Prevent interaction */
```

## 📱 Responsive Breakpoints

```css
@media (max-width: 768px) {
  /* Tablet and below adjustments */
}

@media (max-width: 480px) {
  /* Mobile adjustments */
}
```

## ⚡ Performance Tips

1. Use CSS variables for colors
2. Use hardware-accelerated properties (transform, opacity)
3. Keep animations under 0.6s
4. Use system fonts (no web font overhead)
5. Test on real devices

## ✅ Accessibility Checklist

- [ ] Color contrast > 4.5:1 for text
- [ ] Focus indicators visible
- [ ] Tab order logical
- [ ] Labels on form inputs
- [ ] ARIA labels where needed
- [ ] Keyboard navigation works
- [ ] No flashing animations

## 🔧 CSS Variables Usage

```css
/* Define */
:root {
  --primary-orange: #ff6b35;
}

/* Use */
background: var(--primary-orange);
color: var(--primary-orange);
border: 2px solid var(--primary-orange);
box-shadow: 0 4px 12px rgba(255, 107, 53, 0.3);
```

## 📊 Color Combinations

| Element              | Background      | Text        | Border     |
| -------------------- | --------------- | ----------- | ---------- |
| **Primary Button**   | Orange gradient | White       | Orange     |
| **Secondary Button** | White           | Orange      | Orange     |
| **Success Card**     | Light green     | Green       | Green      |
| **Warning Card**     | Light orange    | Orange      | Orange     |
| **Error Card**       | Light red       | Red         | Red        |
| **Info Card**        | Light blue      | Blue        | Blue       |
| **Feature Card**     | White           | Dark        | Light gray |
| **Active Tab**       | Orange gradient | White       | Orange     |
| **Inactive Tab**     | Light gray      | Medium gray | Gray       |

## 🚀 Quick Start

1. **Change Primary Color**: Edit `--primary-orange` in `:root`
2. **Add Animation**: Define `@keyframes` and apply to element
3. **Adjust Spacing**: Modify padding/margin values
4. **Update Text**: Change text content in components
5. **Add Feature**: Create new `.feature-card` div

## 📚 File References

- **Colors**: `:root` section in App.css
- **Animations**: `@keyframes` definitions in App.css
- **Components**: Class definitions by component name
- **Responsive**: Media queries at bottom of App.css

## 🎯 Design Philosophy

✨ Clean & Professional  
🎨 Modern & Sleek  
🔶 Orange Accent Color  
📱 Mobile-First Responsive  
♿ Accessible & Inclusive  
⚡ Fast & Smooth  
🏛️ Philippines ASC Focused  
💪 Masculine Tone

---

**Last Updated**: 2024  
**Status**: Production Ready  
**Version**: 1.0
