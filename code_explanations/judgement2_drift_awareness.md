# Sprint 3.1: Judgment Drift Awareness - Code Explanation

**Date:** January 18, 2026  
**Files Modified:** `app/templates/index.html`

---

## Summary

Sprint 3.1 adds three meta-cognition components to help users notice judgment shifts within a single session. All components are frontend-only, with NO storage, evaluation, or feedback.

---

## New CSS Classes

### 1. `.initial-take-box`
```css
/* Container for initial instinct input */
background: rgba(139, 92, 246, 0.05);  /* Subtle purple tint */
border: 1px solid rgba(139, 92, 246, 0.2);
border-radius: 8px;
padding: 16px;
margin-bottom: 20px;
```

**Purpose:** Visually distinct area for first impression  
**Color:** Purple (#8b5cf6) at 5% opacity  
**Usage:** Single-line text input before scenario prompts

### 2. `.drift-check-mirror`
```css
/* Container for static reflective questions */
background: linear-gradient(135deg, 
    rgba(167, 139, 250, 0.06), 
    rgba(167, 139, 250, 0.03));
border-left: 3px solid #a78bfa;
border-radius: 8px;
padding: 16px;
margin-bottom: 20px;
```

**Purpose:** Mirror-like reflection zone  
**Color:** Purple (#a78bfa) gradient, quieter than scenario prompts  
**Usage:** Read-only list of 4 static questions

**Bullets:**
```css
.drift-check-mirror li::before {
    content: "↔";  /* Left-right arrow suggests movement */
    color: #a78bfa;
    font-weight: bold;
}
```

### 3. `.drift-articulation-toggle`
```css
/* Container for multiple-choice drift question */
background: rgba(255, 255, 255, 0.03);
border: 1px solid rgba(167, 139, 250, 0.15);
border-radius: 8px;
padding: 16px;
margin-bottom: 20px;
```

**Purpose:** Lightweight interaction zone  
**Color:** Minimal white tint (3%) to avoid authority  
**Usage:** Radio button group with 5 options

**Option Styling:**
```css
.drift-option {
    display: flex;
    align-items: center;
    padding: 8px 12px;
    background: rgba(0, 0, 0, 0.2);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 6px;
    cursor: pointer;
    transition: all 0.2s ease;
}

.drift-option:hover {
    background: rgba(0, 0, 0, 0.3);
    border-color: rgba(167, 139, 250, 0.3);  /* Purple accent on hover */
}
```

---

## New JavaScript Functions

### 1. `renderInitialTake()`

**Purpose:** Render single-sentence input for first instinct

**HTML Structure:**
```html
<div class="initial-take-box">
    <h6>💭 Initial Take</h6>
    <p>Before reviewing the scenarios, what's your first instinct? (1 sentence)</p>
    <input type="text" 
           placeholder="Your immediate impression. Not stored or referenced later."
           aria-label="Initial take"
           maxlength="200">
</div>
```

**Key Features:**
- ✅ Single-line text input (not textarea)
- ✅ 200 character limit
- ✅ No form submission
- ✅ No storage logic
- ✅ Placeholder warns "not stored or referenced later"

**Code:**
```javascript
function renderInitialTake() {
    let html = '<div class="initial-take-box">';
    html += '<h6>💭 Initial Take</h6>';
    html += '<p>Before reviewing the scenarios, what\'s your first instinct? (1 sentence)</p>';
    html += '<input type="text" placeholder="Your immediate impression. Not stored or referenced later." ';
    html += 'aria-label="Initial take" maxlength="200">';
    html += '</div>';
    return html;
}
```

---

### 2. `renderDriftCheckMirror()`

**Purpose:** Display 4 static reflective questions after scenario prompts

**HTML Structure:**
```html
<div class="drift-check-mirror">
    <h6>🔄 Judgment Drift Check</h6>
    <ul>
        <li>Did your initial instinct shift after reviewing the scenarios?</li>
        <li>Which scenario question influenced your thinking most, if any?</li>
        <li>Are you more or less certain now than when you started?</li>
        <li>What aspect of the analysis feels most unclear to you at this moment?</li>
    </ul>
</div>
```

**Key Features:**
- ✅ Questions are IDENTICAL every time (no personalization)
- ✅ Read-only (no input fields)
- ✅ Do NOT reference user's prior input
- ✅ All end with "?" (interrogative)
- ✅ Bullet style: "↔" (left-right arrow)

**Code:**
```javascript
function renderDriftCheckMirror() {
    let html = '<div class="drift-check-mirror">';
    html += '<h6>🔄 Judgment Drift Check</h6>';
    html += '<ul>';
    html += '<li>Did your initial instinct shift after reviewing the scenarios?</li>';
    html += '<li>Which scenario question influenced your thinking most, if any?</li>';
    html += '<li>Are you more or less certain now than when you started?</li>';
    html += '<li>What aspect of the analysis feels most unclear to you at this moment?</li>';
    html += '</ul>';
    html += '</div>';
    return html;
}
```

**Design Rationale:**
- Questions help user notice drift *themselves*
- System does NOT compute drift
- System does NOT compare inputs
- User retains full cognitive control

---

### 3. `renderDriftArticulationToggle()`

**Purpose:** Optional multiple-choice to articulate what changed

**HTML Structure:**
```html
<div class="drift-articulation-toggle">
    <h6>🧭 What changed most, if anything?</h6>
    <div class="drift-options">
        <div class="drift-option">
            <input type="radio" name="drift-toggle" id="drift-0" value="My confidence level shifted">
            <label for="drift-0">My confidence level shifted</label>
        </div>
        <!-- 4 more options... -->
    </div>
</div>
```

**Key Features:**
- ✅ Radio buttons (single selection only)
- ✅ No default selection (user must actively choose)
- ✅ No logic tied to answers
- ✅ Not submitted or stored
- ✅ 5 neutral options

**Options List:**
1. "My confidence level shifted"
2. "I weighted different signals differently"
3. "I noticed new tensions or risks"
4. "My view remained essentially the same"
5. "I'm less certain than before"

**Code:**
```javascript
function renderDriftArticulationToggle() {
    let html = '<div class="drift-articulation-toggle">';
    html += '<h6>🧭 What changed most, if anything?</h6>';
    html += '<div class="drift-options">';
    
    const options = [
        'My confidence level shifted',
        'I weighted different signals differently',
        'I noticed new tensions or risks',
        'My view remained essentially the same',
        'I\'m less certain than before'
    ];
    
    options.forEach((option, index) => {
        html += `<div class="drift-option">`;
        html += `<input type="radio" name="drift-toggle" id="drift-${index}" value="${escapeHtml(option)}">`;
        html += `<label for="drift-${index}">${escapeHtml(option)}</label>`;
        html += `</div>`;
    });
    
    html += '</div>';
    html += '</div>';
    return html;
}
```

**Design Rationale:**
- Options are descriptive, not evaluative
- No "right" or "wrong" choice
- Helps user articulate internal shift
- System does NOT interpret selection

---

## Modified Function

### `renderAnalystJudgmentWorkspace(data)`

**Changes:** Integrated 3 new functions in specific order

**New Flow:**
```javascript
function renderAnalystJudgmentWorkspace(data) {
    let html = '<div class="judgment-workspace">';
    html += '<h5>🎓 Analyst Judgment Workspace</h5>';
    
    // Sprint 3.0 (existing)
    html += renderJudgmentFraming(data);
    
    // Sprint 3.1 (NEW) - Initial Take
    html += renderInitialTake();
    
    // Sprint 3.0 (existing)
    html += renderScenarioThinkingPrompts(data);
    
    // Sprint 3.1 (NEW) - Drift Check
    html += renderDriftCheckMirror();
    
    // Sprint 3.1 (NEW) - Drift Articulation
    html += renderDriftArticulationToggle();
    
    // Sprint 3.0 (existing)
    html += renderUserJudgmentBox();
    
    html += '</div>';
    return html;
}
```

**Placement Rationale:**
1. **Judgment Framing** - System sets context
2. **Initial Take** - User records first instinct
3. **Scenario Prompts** - System asks conditional questions
4. **Drift Check** - User reflects on shift
5. **Drift Articulation** - User names what changed
6. **User Judgment Box** - User writes final synthesis

This creates a natural cognitive flow: initial → stimulus → reflection → synthesis.

---

## Data Flow

```
User Interaction:
1. User reads judgment framing (system-generated)
2. User types initial take (optional)
   ↓
   [INPUT NOT STORED]
   ↓
3. User reads scenario questions
4. User reflects on drift check questions
5. User selects drift articulation (optional)
   ↓
   [SELECTION NOT STORED]
   ↓
6. User writes final judgment (optional)
   ↓
   [TEXT NOT STORED]

System Behavior:
- Renders HTML
- Accepts user input
- Does NOTHING with input
- No localStorage calls
- No backend POST
- No comparison logic
```

---

## Security & Privacy

**No Data Collection:**
- ✅ No `localStorage.setItem()` calls
- ✅ No `fetch()` or `XMLHttpRequest` to backend
- ✅ No cookies set
- ✅ No hidden form submissions
- ✅ No analytics tracking

**Client-Side Only:**
All inputs exist only in browser memory while page is active. Page reload = complete reset.

---

## Accessibility

**ARIA Labels:**
- Initial take input: `aria-label="Initial take"`
- All radio buttons have associated `<label>` elements
- Labels use `for` attribute linking to input `id`

**Keyboard Navigation:**
- Tab through inputs
- Arrow keys navigate radio buttons
- Enter/Space select radio button

**Color Contrast:**
- Text: `#d0d0d0` - `#e0e0e0` (high contrast on dark bg)
- Borders: Visible even at low opacity
- Hover states: Clear visual feedback

---

## Testing Scenarios

### Test 1: Initial Take Isolation
**Steps:**
1. User types in Initial Take
2. User scrolls to Drift Check
3. Check: Drift Check questions do NOT reference input

**Expected:** ✅ Questions are generic, no personalization

### Test 2: No Storage
**Steps:**
1. User types Initial Take: "Bullish outlook"
2. User selects drift toggle: "My confidence level shifted"
3. User reloads page
4. Check: Initial Take is empty, drift toggle unselected

**Expected:** ✅ All inputs reset

### Test 3: No Form Submission
**Steps:**
1. User fills all inputs
2. User presses Enter in Initial Take
3. Check: No page reload, no network request

**Expected:** ✅ No submission occurs

### Test 4: Language Neutrality
**Steps:**
1. Review all text in 3 new components
2. Check for: buy, sell, hold, should, recommend, must

**Expected:** ✅ No prohibited terms found

---

## Edge Cases

### Empty State
**Scenario:** User ignores all 3 new components  
**Behavior:** Sprint 3.0 workspace functions normally  
**Result:** ✅ No errors, no warnings

### Rapid Input Changes
**Scenario:** User types, deletes, re-types Initial Take  
**Behavior:** Input updates normally  
**Result:** ✅ No lag, no storage attempts

### Long Text in Initial Take
**Scenario:** User types >200 characters  
**Behavior:** Input stops at 200 (maxlength)  
**Result:** ✅ Constraint enforced

### Radio Button Deselection
**Scenario:** User wants to unselect drift articulation  
**Behavior:** Radio buttons cannot be deselected (HTML standard)  
**Result:** ⚠️ Known limitation, acceptable for meta-cognition

---

## Performance Impact

**Page Load:** ~200 lines of CSS + ~60 lines of JS  
**Runtime:** Negligible (static HTML generation)  
**Memory:** ~5KB additional HTML per analysis  

**Optimization:**
- No event listeners added
- No DOM manipulation after render
- No intervals or timers
- No network calls

---

## Browser Compatibility

**HTML5 Features Used:**
- `<input type="text" maxlength="200">` - Supported all modern browsers
- `<input type="radio">` - Universal support
- CSS gradients - IE10+
- Flexbox - IE11+ (graceful degradation)

**Fallback Strategy:**
If CSS doesn't load, components are still readable (semantic HTML).

---

## Future Enhancements (Possibilities)

**NOT Implemented (intentionally):**
- Comparing initial take to final judgment
- Highlighting drift magnitude
- Storing drift history
- Personalizing drift check questions
- Suggesting actions based on drift

**Why NOT:**
All would violate core principle: **System must not evaluate or guide user.**

---

## References

- Specification: `prompts/judgement2.txt`
- Sprint 3.0 code: Lines 2150-2425, 1047-1211 in `index.html`
- Sprint 3.1 code: Lines 1194-1334 (CSS), 2560-2620 (JS) in `index.html`
- Related log: `logs/judgement/judgement1_implementation_log.md`
