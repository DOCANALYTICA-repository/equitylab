# UI/UX Quick Reference Guide

## Quick Visual Reference for Analysis Output Enhancements

---

## Color Palette

### Metric Values
```
Positive/Improving: #22c55e (Green) with glow
Negative/Declining: #ef4444 (Red) with glow  
Neutral/N/A:        #6b7280 (Gray) muted
```

### Accent Colors
```
Fundamental:  #3b82f6 (Blue)   - Core analysis
Industry:     #8b5cf6 (Purple) - Industry context
Context:      #f59e0b (Amber)  - Macro context
Judgment:     #a855f7 (Purple) - Insights
Warning:      #eab308 (Yellow) - Boundaries
Success:      #22c55e (Green)  - Confirmations
Danger:       #ef4444 (Red)    - Errors
```

---

## Animation Timing Guide

```css
/* Entrance animations */
slideInUp:  0.5s ease-out  /* Sections, headers */
fadeIn:     0.6s ease-out  /* Navigation, journey */
scaleIn:    0.4s ease-out  /* Cards, content */
pulse:      2s infinite    /* Loading, progress */

/* Interaction transitions */
hover:      0.3s ease      /* Most elements */
focus:      0.2s ease      /* Focus states */
color:      0.3s ease      /* Color changes */

/* Success feedback */
checkmark:  0.5s ease-in-out  /* 2s total display */
```

---

## Component Structure

### Metric Card Pattern
```html
<div class="metric-card">
  <div class="metric-name-row">
    <h6>Metric Name</h6>
    <span class="metric-tag driver">DRIVER</span>
  </div>
  
  <div class="metric-value-row">
    <div class="metric-value positive">42.5%</div>
    <span class="trend-badge trend-improving">improving</span>
    <span class="confidence-badge confidence-high">high</span>
  </div>
  
  <div class="metric-gauge">
    <div class="metric-gauge-fill positive" style="width: 85%"></div>
  </div>
  
  <div class="why-matters-box">
    💡 Why this matters...
  </div>
</div>
```

### Card Container Pattern
```html
<div class="card mb-6 border-l-4 border-accent-fundamental">
  <div class="card-header bg-accent-fundamental/10">
    <h6 class="card-title">Section Title</h6>
  </div>
  <div class="card-body space-y-4">
    <!-- Content here -->
  </div>
</div>
```

### Event Card Pattern
```html
<div class="event-card">
  <h6 class="event-headline">Event Title</h6>
  
  <div class="event-meta">
    <span class="event-type-badge">EARNINGS</span>
    <span>📅 2024-01-15</span>
  </div>
  
  <div class="event-context-note">
    Context and impact...
  </div>
</div>
```

---

## Typography Scale

```css
/* Headers */
h1, .results-header:     text-3xl (30px)
h2, .section-title:      text-2xl (24px)
h3, .card-title:         text-xl  (20px)
h4, .subsection-title:   text-lg  (18px)
h5, .metric-name:        text-base (16px)
h6, .label:             text-sm  (14px)

/* Values */
.metric-value:           text-3xl (30px) - Desktop
                        text-2xl (24px) - Mobile
                        text-xl  (20px) - Small Mobile

/* Body text */
p, .detail-paragraph:    text-sm  (14px)
.text-secondary:         text-sm  (14px)
.text-muted:            text-xs  (12px)
```

---

## Spacing System

```css
/* Card spacing */
.card padding:         p-6 (24px)
.card-header padding:  px-5 py-3 (20px 12px)
.card-body padding:    p-5 (20px)

/* Section spacing */
margin-bottom:         mb-6 (24px) - Standard
                      mb-8 (32px) - Between major sections

/* Content spacing */
gap between items:     gap-4 (16px)
space-y:              space-y-4 (16px between children)
```

---

## Hover State Reference

```css
/* Cards */
.card:hover
  - shadow-md → shadow-lg
  - border opacity increases
  - translateY(-2px)

/* Badges */
.confidence-badge:hover
  - scale-110
  - shadow-md

.trend-badge:hover
  - scale-110

/* Event Cards */
.event-card:hover
  - shadow-lg
  - translateY(-1px)
  - border glow

/* Metric Tags */
.metric-tag:hover
  - scale-105
  - shadow-md
```

---

## Icon Reference

```
💡 - Why This Matters sections
✓  - Strengths, completed items
⚠  - Risks, warnings
→  - Next steps, bridges, transitions
📅 - Dates
📊 - Data points
↗  - Improving trends
↘  - Declining trends
→  - Stable trends
```

---

## Gauge Visualization

```css
/* Gauge structure */
.metric-gauge {
  height: 4px;
  background: #374151 (gray);
  border-radius: 9999px;
}

.metric-gauge-fill {
  height: 100%;
  border-radius: 9999px;
  transition: width 0.5s ease-out;
}

/* Width calculation */
width = min(abs(value), 100)%

/* Color by trend */
.positive: linear-gradient(90deg, #22c55e, #10b981)
.negative: linear-gradient(90deg, #ef4444, #dc2626)
.neutral:  linear-gradient(90deg, #6b7280, #4b5563)
```

---

## Responsive Breakpoints

```css
/* Desktop (default) */
@media (min-width: 769px)
  - Full navigation layout
  - 3-column grids
  - Large font sizes
  - Full card padding

/* Tablet/Mobile */
@media (max-width: 768px)
  - 2-column navigation
  - Reduced font sizes
  - Smaller card padding
  - Stacked layouts

/* Small Mobile */
@media (max-width: 480px)
  - Single column
  - Minimal font sizes
  - Compact spacing
  - Full-width buttons
```

---

## Loading State Structure

```html
<div class="space-y-6 animate-pulse">
  <!-- Header skeleton -->
  <div class="space-y-2">
    <div class="h-8 bg-dark-hover rounded w-3/4"></div>
    <div class="h-4 bg-dark-hover rounded w-2/5"></div>
  </div>
  
  <!-- Navigation skeleton -->
  <div class="h-12 bg-dark-hover rounded"></div>
  
  <!-- Card grid skeleton -->
  <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
    <div class="h-32 bg-dark-hover rounded"></div>
    <div class="h-32 bg-dark-hover rounded"></div>
    <div class="h-32 bg-dark-hover rounded"></div>
  </div>
  
  <!-- Text skeleton -->
  <div class="space-y-2">
    <div class="h-4 bg-dark-hover rounded"></div>
    <div class="h-4 bg-dark-hover rounded w-3/5"></div>
  </div>
</div>
```

---

## Success Animation

```javascript
// After analysis completes
const successIndicator = document.createElement('div');
successIndicator.className = 'success-checkmark';
successIndicator.innerHTML = '✓';
responseArea.prepend(successIndicator);

setTimeout(() => {
  successIndicator.remove();
}, 2000);
```

```css
.success-checkmark {
  position: fixed;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  font-size: 4rem;
  color: #22c55e;
  animation: checkmark 0.5s ease-in-out;
  z-index: 1000;
}
```

---

## Class Naming Conventions

### State Classes
```
.positive    - Green, improving, good
.negative    - Red, declining, bad
.neutral     - Gray, stable, N/A
.active      - Currently selected
.show        - Visible state
.disabled    - Inactive state
```

### Size Modifiers
```
.text-3xl    - Large values
.text-2xl    - Headers
.text-xl     - Subheaders
.text-base   - Normal text
.text-sm     - Secondary text
.text-xs     - Labels, metadata
```

### Spacing Modifiers
```
.p-6         - Padding (24px)
.mb-6        - Margin bottom (24px)
.gap-4       - Gap between items (16px)
.space-y-4   - Vertical spacing (16px)
```

---

## Best Practices

### DO ✅
- Use color coding for quick insights (green/red)
- Add hover effects for interactive elements
- Provide loading feedback during analysis
- Use consistent spacing throughout
- Respect accessibility preferences
- Test on mobile devices
- Use semantic HTML
- Add ARIA labels where needed

### DON'T ❌
- Overuse animations (keep subtle)
- Use color alone to convey information
- Forget keyboard navigation
- Ignore reduced motion preferences
- Use tiny font sizes on mobile
- Create excessive contrast
- Nest cards too deeply
- Block the main thread with animations

---

## Common Patterns

### Adding a new metric with gauge
```javascript
const trend = 'improving'; // or 'declining', 'stable'
const value = 75; // numeric value
const colorClass = trend === 'improving' ? 'positive' : 
                   trend === 'declining' ? 'negative' : '';

html += `<div class="metric-value ${colorClass}">${value}%</div>`;
html += `<div class="metric-gauge">`;
html += `  <div class="metric-gauge-fill ${colorClass}" 
              style="width: ${value}%"></div>`;
html += `</div>`;
```

### Adding a new card section
```javascript
html += `<div class="card mb-6 border-l-4 border-accent-fundamental">`;
html += `  <div class="card-header bg-accent-fundamental/10">`;
html += `    <h6 class="card-title">Section Title</h6>`;
html += `  </div>`;
html += `  <div class="card-body space-y-4">`;
html += `    <!-- Content -->`;
html += `  </div>`;
html += `</div>`;
```

### Adding a trend badge
```javascript
const trend = 'improving';
html += `<span class="trend-badge trend-${trend}">${trend}</span>`;
// Arrow automatically added via CSS ::before
```

---

## Testing Quick Checks

1. ✅ Run analysis on any ticker
2. ✅ Check metric values are color-coded
3. ✅ Verify gauges appear and animate
4. ✅ Hover over cards and badges
5. ✅ Resize window to test responsive
6. ✅ Use keyboard to navigate
7. ✅ Check loading skeleton appears
8. ✅ Verify success checkmark shows

---

## File Locations

```
CSS:  app/static/css/tailwind-app.css
HTML: app/templates/index.html
Docs: logs/ui_ux_improvements_summary.md
      logs/ui_ux_quick_reference.md (this file)
```

---

## Support & Troubleshooting

### Animations not playing?
- Check `prefers-reduced-motion` setting
- Verify class names are correct
- Ensure Tailwind CDN is loaded

### Colors not showing?
- Verify value class is added (`.positive`, `.negative`)
- Check trend direction logic
- Inspect element to see applied classes

### Gauges not rendering?
- Ensure value is numeric
- Check style attribute width calculation
- Verify `.metric-gauge` and `.metric-gauge-fill` classes

### Mobile layout broken?
- Test on actual device or Chrome DevTools
- Check media query breakpoints
- Verify responsive classes are applied

---

## Version Info

**Last Updated**: 2024
**Tailwind Version**: 3.x (CDN)
**Browser Support**: Modern browsers (Chrome, Firefox, Safari, Edge)
**Mobile Support**: iOS Safari, Chrome Mobile
