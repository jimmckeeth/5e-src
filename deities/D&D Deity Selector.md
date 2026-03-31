# **D\&D Deity Selector** 

I want a new interactive deity selection system for D\&D. I don't want the system to restrict player choices, but to guide them to make it easier to find a good fit. So they will always have access to all the options, but will have a good indication of which deities are the best fit.

## **Main Selection Criteria**

The main selection criteria:

1. Player alignment  
2. Pantheon  
3. Player Classes and how they relate to deity domains   
4. Player Race/Species and how they relate to deity domains 

Notice that some deities are replicated between pantheons, for example Faerûnian and forgotten realms share a lot of the same deities, so we wouldn’t want to display them twice. On alignment it would favor exact matches, or off by one on a single axis. 

For Paladin, Cleric, and other religious oriented classes the deity selection is much more important. For example they carry a holy symbol to their deity, and may practice 

### **Alignment**

The alignment is evaluated on a two-axis system (Morality vs. Order), represented in the 3x3 grid below:

| Lawful Good (LG) | Neutral Good (NG) | Chaotic Good (CG) |
| :---- | :---- | :---- |
| Lawful Neutral (LN) | True Neutral (N) | Chaotic Neutral (CN) |
| Lawful Evil (LE) | Neutral Evil (NE) | Chaotic Evil (CE) |

Typically a deity is a close match if they only vary by one on a single axis. For example a LG player would be a good match with a LG, NG, or LN deity since those match or are only off by one.

### **Additional Selection Criteria**

Depending on the number of deities matching and which deities additional selection criteria might be available. 

## **Presentation Models**

All of the selection criteria should be visible all the time, and as the user changes their selection the various deities are ranked based on how well they match. The simplest solution is a grid or list, but we can do better.

### **Deity Venn Diagram**

As criteria change the deities are moved into different circles of a venn diagram. A deity that matches all selection criteria would be in a slightly larger text with greater contrast. Then the fewer criteria the deity has the smaller text and lower contrast the font is. This keeps all the deities visible, but makes the best matches obvious. 

I like the idea of leaning into the fantasy religious mystical aesthetic. The deity names should be slowly moving around (unless one is selected), and as selection criteria changes they should fly to their new location.

## **Alternative Presentation Models**

These are just for possible future reference if the venn diagram doesn’t work out.

### **1\. Concentric Rings (Dartboard Model)**

* **Center (Bullseye):** Perfect matches.  
* **Inner Rings:** Partial matches, expanding outward based on a decreasing number of matched criteria.  
* **Outermost Ring:** Non-matches.  
* **Interaction:** All deities remain clickable entities within their respective rings.

### **2\. Scatter Plot / Heatmap**

* **Axes:** Map deities on a 2D plane (e.g., X-axis: Law/Chaos, Y-axis: Good/Evil).  
* **Visual Indicators:** Use node size, color saturation, or pulsing animations to indicate match strength based on secondary criteria (class, race, domain).

### **3\. Visual Hierarchy Grid**

* **Layout:** Standard gallery or grid layout.  
* **Exact Matches:** Rendered at full size and full opacity/color.  
* **Partial Matches:** Slightly scaled down or partially desaturated.  
* **Non-Matches:** Heavily faded or dimmed, but retain full readability and interactivity on hover.

### **4\. Radar Charts (Spider Graphs)**

* **Mechanic:** Generate a base polygon representing the user's weighted criteria.  
* **Display:** Overlay individual deity polygons onto the user's base polygon within a grid of cards.  
* **Advantage:** Provides immediate visual feedback on which specific traits align or conflict.

### **5\. Node Graph / Interactive Constellation**

* **Grouping:** Cluster deities by Pantheon or primary domain.  
* **Visual Indicators:** Match quality determines node size or brightness.  
* **Interaction:** Users pan and zoom through clusters, selecting specific nodes to view deity details.