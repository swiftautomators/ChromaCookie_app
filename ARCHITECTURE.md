ChromaCookie: Technical Specifications & Operational Logic
1. Project Goal
Build a vertical SaaS for "Cookieteers" (home-based custom cookie bakers) that unifies Order Management (CRM), Manufacturing Physics (Color Mixing & Dough Calc), and Creative Design (GenAI).

2. Core Tech Stack
Frontend: Next.js 14 (App Router), Tailwind CSS, Lucide React (UI Components).

Backend/Logic: Python (FastAPI) - chosen for superior math/science libraries (numpy, scipy, trimesh).

Database (Headless): Notion API. The user's Notion workspace acts as the DB.

AI Layer: Google Gemini 3 (Nano Banana Pro) via Google AI Studio API.

Image Processing: trimesh (STL generation), potrace (Vectorization), colormath (Delta E calculations).

3. Module Definitions
A. The "Alchemist" Color Engine (Python)
Problem: Users mix food coloring (Subtractive) but view screens (Additive). Logic:

Input: Target HEX code (from client image).

Algorithm: Kubelka-Munk (K-M) Theory. Do NOT use simple RGB averaging.

Database: Define pigment_coefficients for "Americolor Soft Gel" (K and S values).

Output: Volumetric recipe (e.g., "3 parts Lemon Yellow, 1 part Ivory").

Constraint: Must account for "Drying Shift" (Royal icing dries approx. 15% darker).

B. The "CutterCad" Factory (Python)
Problem: Custom 3D printed cutters take weeks to ship. Logic:

Input: Black/White PNG or SVG.

Process: Trace bitmap to vector path.

Extrusion:

Cutting Wall: 0.8mm thick, 15mm height.

Handle/Base: 5mm wide, 2mm height.

Output: .stl file ready for slicing.

C. The "Smart Dough" CRM (Notion Integration)
Problem: Variable costs are ignored by hobbyists. Logic:

Connect to Notion DB Orders.

When Status changes to "Quoting":

Fetch Cookie_Count and Design_Complexity (1-5).

Calculate Icing_Volume_Total = (Surface Area * 0.5cm depth) * 1.25 (waste factor).

Write result to Notion property Estimated_Cost.

D. "Nano Design" Studio (Gemini 3 API)
Problem: Clients struggle to visualize custom sets. Logic:

User Input: "Winter wonderland baby shower, pastel pink and silver."

System Prompt: Construct a prompt for Nano Banana Pro to generate a flat-lay image of sugar cookies with specific royal icing textures.

Output: 3 variants of the design for client approval.