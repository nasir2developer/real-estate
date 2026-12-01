"""Guide (blog) content for Abro Real Estate. Edit here, then run scripts/build.py.
Bodies are HTML. Internal links are root-relative."""

DISCLAIMER = ("This guide is general information from Abro Real Estate, not legal or tax advice. "
              "Fees, tax rates and office procedures change, so confirm the current position with the "
              "Sub-Registrar, the Mukhtiarkar office or a lawyer before you pay.")

POSTS = [
    {
        "slug": "marla-to-square-feet-sindh-land-units",
        "title": "Marla to Square Feet: Land Units in Sindh (Acre, Ghunta, Jareb, Gaz)",
        "h1": "Marla to Square Feet, and the Land Units Used in Sindh",
        "desc": "1 marla = 272.25 square feet (225 sq ft in some schemes). Convert marla, kanal, gaz, ghunta, jareb and acre with a free calculator and tables for Sindh.",
        "tag": "Land units",
        "image": "buying",
        "answer": "<strong>One marla is 272.25 square feet</strong> (30.25 square yards) in the traditional measure. Some housing schemes use a smaller marla of 225 square feet, so always ask which one is meant. In Sindh, town plots are usually sold in square yards (gaz) and farmland in acres, jarebs and ghuntas.",
        "body": """
<h2>Land unit calculator</h2>
<div class="calc" id="unitCalc">
  <div class="calc-row">
    <div><label for="calcValue">Amount</label><input id="calcValue" type="number" min="0" step="any" value="5" inputmode="decimal"></div>
    <div><label for="calcUnit">Unit</label>
      <select id="calcUnit">
        <option value="marla">Marla (272.25 sq ft)</option>
        <option value="marla225">Marla (225 sq ft)</option>
        <option value="kanal">Kanal</option>
        <option value="gaz">Square yard (gaz)</option>
        <option value="ghunta">Ghunta</option>
        <option value="jareb">Jareb</option>
        <option value="acre">Acre</option>
        <option value="sqft">Square feet</option>
      </select></div>
  </div>
  <output id="calcOut" aria-live="polite">5 marla (272.25 sq ft) = 1,361.25 sq ft</output>
</div>

<h2>Marla to square feet table</h2>
<p>The first column uses the traditional marla of 272.25 square feet. The second uses the 225 square foot marla that some developers and housing schemes follow.</p>
<div class="table-wrap"><table>
<thead><tr><th>Marla</th><th>Sq ft (272.25)</th><th>Sq ft (225)</th><th>Sq yards (272.25)</th></tr></thead>
<tbody>
<tr><td>1 marla</td><td>272.25</td><td>225</td><td>30.25</td></tr>
<tr><td>2 marla</td><td>544.5</td><td>450</td><td>60.5</td></tr>
<tr><td>3 marla</td><td>816.75</td><td>675</td><td>90.75</td></tr>
<tr><td>4 marla</td><td>1,089</td><td>900</td><td>121</td></tr>
<tr><td>5 marla</td><td>1,361.25</td><td>1,125</td><td>151.25</td></tr>
<tr><td>6 marla</td><td>1,633.5</td><td>1,350</td><td>181.5</td></tr>
<tr><td>7 marla</td><td>1,905.75</td><td>1,575</td><td>211.75</td></tr>
<tr><td>8 marla</td><td>2,178</td><td>1,800</td><td>242</td></tr>
<tr><td>10 marla</td><td>2,722.5</td><td>2,250</td><td>302.5</td></tr>
<tr><td>20 marla (1 kanal)</td><td>5,445</td><td>4,500</td><td>605</td></tr>
</tbody></table></div>

<h2>Units actually used in Sindh</h2>
<p>Marla and kanal are mostly Punjab and Khyber Pakhtunkhwa units. In Larkana, Naudero, Sukkur and the rest of Sindh you will more often hear these:</p>
<div class="table-wrap"><table>
<thead><tr><th>Unit</th><th>Equals</th><th>Square feet</th><th>Used for</th></tr></thead>
<tbody>
<tr><td>1 square yard (gaz)</td><td>9 sq ft</td><td>9</td><td>Town plots and houses</td></tr>
<tr><td>1 ghunta</td><td>121 sq yards, or 4 marla</td><td>1,089</td><td>Small pieces of farmland</td></tr>
<tr><td>1 jareb</td><td>20 ghunta, or half an acre</td><td>21,780</td><td>Farmland</td></tr>
<tr><td>1 acre</td><td>40 ghunta, 2 jareb, 4,840 sq yards</td><td>43,560</td><td>Farmland</td></tr>
</tbody></table></div>
<p>So a 120 square yard plot is 1,080 square feet, and a 240 square yard plot is 2,160 square feet. One acre is 160 marla at 272.25 square feet per marla, or 8 kanal.</p>
<p>The size of a jareb has varied from region to region. In upper Sindh it is commonly treated as half an acre, but ask the seller and check the area written in the land record, which is recorded in acres and ghuntas.</p>

<h2>Why the two marla sizes matter</h2>
<p>The difference between a 272.25 and a 225 square foot marla is more than 17 percent. On a 5 marla plot that is 236 square feet, about the size of a room. Before you agree a price per marla, ask for the plot's dimensions in feet and work out the square footage yourself.</p>

<h2>How to measure a plot yourself</h2>
<ol>
<li>Measure the length and the width in feet.</li>
<li>Multiply them to get square feet. A plot 30 ft by 45 ft is 1,350 sq ft.</li>
<li>Divide by 9 for square yards (150 sq yards), or by 272.25 for marla (about 4.96 marla).</li>
<li>For an irregular plot, split it into rectangles and triangles, work out each and add them up.</li>
</ol>
<p>If you are buying in <a href="/areas/naudero/">Naudero</a> or <a href="/areas/larkana/">Larkana</a> and want a second opinion on a plot's size or price, <a href="/#contact">ask Abro Real Estate</a>.</p>
""",
        "faqs": [
            ("How many square feet are in one marla?", "One marla is 272.25 square feet in the traditional measure. Some housing schemes use 225 square feet per marla."),
            ("How many square feet is 5 marla?", "5 marla is 1,361.25 square feet at 272.25 sq ft per marla, or 1,125 square feet where a 225 sq ft marla is used."),
            ("How many square feet is 10 marla?", "10 marla is 2,722.5 square feet at 272.25 sq ft per marla, or 2,250 square feet at 225 sq ft per marla."),
            ("How many marla are in one acre?", "One acre is 43,560 square feet, which is 160 marla at 272.25 sq ft per marla. It also equals 8 kanal or 40 ghunta."),
            ("How many square feet is one ghunta?", "One ghunta is 1,089 square feet, or 121 square yards. Forty ghuntas make one acre."),
        ],
        "related": ["buying-plot-in-naudero-larkana", "agricultural-land-in-sindh-buying-guide"],
    },
    {
        "slug": "sindh-land-record-check-online",
        "title": "Sindh Land Record: How to Check Online by CNIC or Name",
        "h1": "How to Check a Sindh Land Record Online",
        "desc": "Step-by-step guide to checking Sindh land records online by CNIC or name on the Board of Revenue portal, what the result shows, and what to verify in person.",
        "tag": "Land records",
        "image": "consultation",
        "answer": "You can search Sindh land records online on the Board of Revenue Sindh portal, <strong>sindhzameen.gos.pk</strong>, by CNIC number or by the owner's name. The search shows land recorded under that person. Treat it as a first check, then get a certified copy of the record of rights from the revenue office before you buy.",
        "body": """
<h2>Steps to check a land record online</h2>
<ol>
<li>Open the Board of Revenue Sindh land record portal at <strong>sindhzameen.gos.pk</strong>.</li>
<li>Choose how you want to search: by <strong>CNIC number</strong> or by <strong>name</strong>.</li>
<li>For a CNIC search, type the 13-digit CNIC of the person whose land you want to see and complete the captcha.</li>
<li>For a name search, select the district, taluka and deh, then enter the owner's name.</li>
<li>Read the result. It lists the land entries recorded under that person, with the deh, survey numbers and share.</li>
</ol>
<p>The portal is run by the provincial government and its layout changes from time to time, so the buttons you see may be worded a little differently.</p>

<h2>Words you will see in a Sindh land record</h2>
<ul>
<li><strong>Deh</strong>: the revenue village. Every piece of rural land belongs to a deh.</li>
<li><strong>Tapo</strong>: a group of dehs looked after by one Tapedar, the village revenue official.</li>
<li><strong>Taluka</strong>: the sub-district, headed by the Mukhtiarkar. Naudero, for example, is in <a href="/areas/ratodero/">Ratodero Taluka</a>.</li>
<li><strong>Survey number</strong>: the number of the individual field or plot.</li>
<li><strong>Village Form VII</strong>: the record of rights, which shows who owns each survey number and in what share.</li>
<li><strong>Khata</strong>: an owner's account in that record.</li>
</ul>

<h2>What the online search cannot tell you</h2>
<p>An online result is useful, but it is not enough on its own to hand over money. It may not show:</p>
<ul>
<li>a recent sale or inheritance that has not been entered yet,</li>
<li>a court case, stay order or family dispute over the land,</li>
<li>a bank loan or mortgage against it,</li>
<li>who is physically in possession,</li>
<li>city plots and houses that are recorded with a development authority, municipality or housing scheme instead of the revenue record.</li>
</ul>

<h2>Checks to make in person</h2>
<ol>
<li>Get a <strong>certified copy of the record of rights</strong> for the survey numbers from the revenue office or a Board of Revenue service centre.</li>
<li>Match the seller's <strong>CNIC</strong> with the name in the record. If the land is inherited, ask whether the inheritance mutation (foti khata) has been completed for all heirs.</li>
<li>Ask at the <strong>Sub-Registrar's office</strong> about earlier registered deeds on the property.</li>
<li>Visit the land. Confirm the boundaries with the neighbours and see who is cultivating or living on it.</li>
</ol>
<p>Our <a href="/blog/verify-property-before-buying-sindh/">property verification checklist</a> covers each step in more detail. If the land is in Larkana District, <a href="/#contact">Abro Real Estate</a> can go through the papers with you.</p>
""",
        "faqs": [
            ("Can I check Sindh land records online by CNIC?", "Yes. The Board of Revenue Sindh portal, sindhzameen.gos.pk, lets you search by CNIC number. Enter the 13-digit CNIC and the captcha to see land recorded under it."),
            ("Which website is used for land records in Sindh?", "The Board of Revenue Sindh land record portal is sindhzameen.gos.pk."),
            ("What is Form VII in Sindh?", "Village Form VII is the record of rights kept by the revenue department. It shows who owns each survey number in a deh and in what share."),
            ("Is the online land record enough to buy property?", "No. Use it as a first check. Before buying, get a certified copy of the record of rights, check for disputes and loans, and confirm possession on the ground."),
        ],
        "related": ["verify-property-before-buying-sindh", "property-transfer-sale-deed-sindh"],
    },
    {
        "slug": "verify-property-before-buying-sindh",
        "title": "How to Verify Property Before Buying in Sindh: 9 Checks",
        "h1": "How to Verify a Property Before Buying in Sindh",
        "desc": "Nine checks to make before you buy a plot, house or land in Sindh: ownership record, seller identity, title chain, dues, disputes, possession, measurement and more.",
        "tag": "Buying safely",
        "image": "buying",
        "answer": "Before buying property in Sindh, confirm nine things: <strong>the ownership record, the seller's identity, the chain of title, any loan or dispute, inheritance shares, the measured size, physical possession, approvals for the scheme, and unpaid dues</strong>. Pay only a small token until these are checked, and pay the balance at registration.",
        "body": """
<h2>The 9 checks</h2>
<ol>
<li><strong>Ownership record.</strong> For land, get a certified copy of the record of rights (Village Form VII) for the survey numbers. For a city plot or house, ask the development authority, municipality or housing scheme for the current ownership record. You can start with an <a href="/blog/sindh-land-record-check-online/">online Sindh land record search</a>.</li>
<li><strong>Seller's identity.</strong> The name and CNIC of the person selling must match the record. If someone is selling on another person's behalf, ask for a registered power of attorney and confirm that the owner is alive and the power has not been cancelled.</li>
<li><strong>Chain of title.</strong> Ask for the earlier sale deeds or allotment papers that show how the seller came to own the property. Each link should connect to the next.</li>
<li><strong>Loans and court cases.</strong> Ask directly whether the property is mortgaged or under any case, and check at the Sub-Registrar's office and with the revenue office. An original title document held by a bank is a warning sign.</li>
<li><strong>Inheritance.</strong> If the owner has died, every legal heir has a share. Make sure the inheritance mutation is complete and that all heirs, including sisters and daughters, are signing.</li>
<li><strong>Size and boundaries.</strong> Measure the plot yourself and compare it with the papers. See our <a href="/blog/marla-to-square-feet-sindh-land-units/">land unit guide</a> for the conversions.</li>
<li><strong>Possession.</strong> Visit more than once. Find out who lives on or cultivates the land and whether they will leave. Speak to the neighbours.</li>
<li><strong>Scheme approvals.</strong> For a plot in a housing scheme, ask for the approved layout plan and check that your plot number exists on it.</li>
<li><strong>Dues.</strong> Ask for proof that property tax, land revenue, water charges and utility bills are paid up.</li>
</ol>

<h2>How to pay safely</h2>
<ul>
<li>Put the deal in a written agreement to sell, with the price, the payment dates and the date for registration.</li>
<li>Keep the token small until your checks are done.</li>
<li>Pay through a bank, by pay order or cheque, so there is a record.</li>
<li>Pay the balance when the sale deed is registered, not before. See <a href="/blog/property-transfer-sale-deed-sindh/">how property transfer works in Sindh</a>.</li>
</ul>

<h2>Warning signs</h2>
<ul>
<li>A price far below the market with pressure to decide today.</li>
<li>Only photocopies, never the original papers.</li>
<li>A seller who avoids going to the revenue office or the Sub-Registrar.</li>
<li>Heirs who are "abroad" or "will sign later".</li>
<li>A request for the full payment in cash before registration.</li>
</ul>
<p>Buying in <a href="/areas/naudero/">Naudero</a>, <a href="/areas/larkana/">Larkana</a> or <a href="/areas/sukkur/">Sukkur</a>? <a href="/#contact">Talk to Mukhtiar Ali</a> before you pay a token.</p>
""",
        "faqs": [
            ("How do I check who owns a property in Sindh?", "For land, get a certified copy of the record of rights (Village Form VII) from the revenue office, and start with a search on sindhzameen.gos.pk. For city plots and houses, ask the relevant development authority, municipality or housing scheme."),
            ("How much token should I pay?", "Keep the token small until you have verified ownership, disputes and possession. Put the terms in a written agreement and pay the balance at registration."),
            ("Is a power of attorney safe to buy from?", "Only if it is registered, still valid and the owner is alive. Confirm it with the office where it was registered and, where possible, speak to the owner directly."),
            ("What should I check for inherited property?", "Check that the inheritance mutation is complete and that every legal heir, including women in the family, is signing the sale."),
        ],
        "related": ["sindh-land-record-check-online", "property-transfer-sale-deed-sindh"],
    },
    {
        "slug": "buying-plot-in-naudero-larkana",
        "title": "Buying a Plot in Naudero or Larkana: A Local Guide",
        "h1": "Buying a Plot in Naudero or Larkana",
        "desc": "A local guide to buying a residential plot in Naudero or Larkana: choosing the area, checking access and utilities, comparing prices and completing the paperwork.",
        "tag": "Buying",
        "image": "hero",
        "answer": "To buy a plot in Naudero or Larkana, <strong>decide your purpose and budget, shortlist areas, compare recent deals, check access, water, electricity and drainage, verify ownership, then register the sale deed</strong>. Naudero suits buyers who want a family home in a smaller town; Larkana offers more schemes, services and rental demand.",
        "body": """
<h2>Naudero or Larkana?</h2>
<p><a href="/areas/naudero/">Naudero</a> is a town in Ratodero Taluka, about 20 km from Larkana. Plots here are mostly bought by local families who want to build near relatives, the bazaar and their land. <a href="/areas/larkana/">Larkana</a> is the divisional headquarters, with hospitals, colleges, offices and markets, so it has more housing schemes and stronger demand from tenants.</p>
<div class="table-wrap"><table>
<thead><tr><th></th><th>Naudero</th><th>Larkana</th></tr></thead>
<tbody>
<tr><td>Type of place</td><td>Town in Ratodero Taluka</td><td>City, division headquarters</td></tr>
<tr><td>Typical buyer</td><td>Local families building a home</td><td>Families, professionals, investors</td></tr>
<tr><td>Supply</td><td>Individual plots</td><td>Colonies and housing schemes</td></tr>
<tr><td>Rental demand</td><td>Limited</td><td>Steady, from students and staff</td></tr>
</tbody></table></div>

<h2>What to look at on the ground</h2>
<ul>
<li><strong>Access.</strong> How wide is the street, and is it paved? Can a car or a loaded trolley reach the plot in the rainy season?</li>
<li><strong>Level and drainage.</strong> Low-lying plots hold water. Northern Sindh has seen serious flooding, so ask neighbours what happened in past heavy rains and how much filling the plot needs.</li>
<li><strong>Water.</strong> Ask about the quality of groundwater on that street, since it varies over short distances.</li>
<li><strong>Electricity and gas.</strong> Check how far the nearest connection is and who pays to extend it.</li>
<li><strong>Surroundings.</strong> Walk to the nearest school, mosque, clinic and shops.</li>
<li><strong>Shape and frontage.</strong> A regular rectangle with a good front is easier to build on and to resell.</li>
</ul>

<h2>Comparing prices</h2>
<p>There is no price list for plots in small towns. The only reliable guide is what similar plots nearby have actually sold for recently. Compare price per square yard or square foot, not per plot, and make sure both sides mean the same unit. Our <a href="/blog/marla-to-square-feet-sindh-land-units/">land unit guide</a> explains gaz, marla and ghunta.</p>

<h2>Paperwork</h2>
<ol>
<li>Verify ownership and check for disputes. Follow the <a href="/blog/verify-property-before-buying-sindh/">9-point verification checklist</a>.</li>
<li>Sign a written agreement to sell and pay a small token.</li>
<li>Register the sale deed at the Sub-Registrar's office and pay the balance. See <a href="/blog/property-transfer-sale-deed-sindh/">property transfer in Sindh</a>.</li>
<li>Have the record updated in your name.</li>
</ol>
<p>Abro Real Estate has sold 178 residential plots over 15 years. If you want to see what is available now, <a href="/#contact">call or WhatsApp Mukhtiar Ali</a>.</p>
""",
        "faqs": [
            ("Is Naudero a good place to buy a plot?", "It suits buyers who want a family home in a smaller town close to relatives and farmland. Buyers who want rental income or more services usually look at Larkana city."),
            ("How do I know a fair price for a plot in Larkana?", "Compare recent sales of similar plots in the same area, on a price per square yard or square foot basis. A local agent can tell you what has actually sold."),
            ("What should I check before buying a plot?", "Access road, level and drainage, water quality, electricity, the plot's exact measurements and, above all, the ownership documents."),
            ("How far is Naudero from Larkana?", "Naudero is about 20 km north-east of Larkana city."),
        ],
        "related": ["verify-property-before-buying-sindh", "marla-to-square-feet-sindh-land-units"],
    },
    {
        "slug": "agricultural-land-in-sindh-buying-guide",
        "title": "Buying Agricultural Land in Sindh: What to Check First",
        "h1": "Buying Agricultural Land in Sindh",
        "desc": "What to check before buying agricultural land in Sindh: survey numbers, record of rights, water share, access, soil, possession and the transfer process.",
        "tag": "Agricultural land",
        "image": "selling",
        "answer": "When buying agricultural land in Sindh, check <strong>the survey numbers and record of rights, the water source and share, road access, soil and drainage, who is in possession, and whether all co-owners are selling</strong>. Land is measured in acres, jarebs and ghuntas, and the sale is completed by a registered deed followed by mutation in the buyer's name.",
        "body": """
<h2>1. Identify the land exactly</h2>
<p>Farmland is identified by its <strong>deh</strong> (revenue village) and <strong>survey numbers</strong>. Ask the seller for both, then get a certified copy of the record of rights (Village Form VII) for those survey numbers. The area will be written in acres and ghuntas: 40 ghuntas make one acre. An <a href="/blog/sindh-land-record-check-online/">online land record search</a> is a good first step.</p>

<h2>2. Water</h2>
<p>In upper Sindh the value of land depends on water more than anything else. Ask:</p>
<ul>
<li>Which canal, distributary or watercourse irrigates the land?</li>
<li>Is the land near the head or the tail of the watercourse? Tail-end land often gets less water.</li>
<li>What is the land's turn in the rotation, and is it officially sanctioned?</li>
<li>Is there a tubewell, and is the groundwater sweet or brackish?</li>
</ul>
<p>Visit in the sowing season if you can, and ask neighbouring farmers how reliable the supply has been.</p>

<h2>3. Access and position</h2>
<p>Check that there is a proper path to the land that does not depend on a neighbour's goodwill. Land on a metalled road or close to a town is easier to farm, lease out and resell.</p>

<h2>4. Soil, level and drainage</h2>
<p>Much of Larkana, Qambar Shahdadkot and Shikarpur is rice country, with heavy soils that hold water. Look for patches of salinity or waterlogging, and ask what was grown in the last few seasons and what yield it gave. Ask too how the land fared in past floods.</p>

<h2>5. Possession and tenants</h2>
<p>Find out who is cultivating the land today. If it is a tenant farmer (hari) or a leaseholder, agree in writing when and how possession will pass to you.</p>

<h2>6. Co-owners and inheritance</h2>
<p>Family land is often held jointly. Make sure the seller's share is clearly recorded, that the inheritance mutation is done, and that every co-owner whose share you are buying signs the deed.</p>

<h2>7. Transfer</h2>
<p>Agree the price per acre or per jareb in writing, register the sale deed at the Sub-Registrar's office, and then have the mutation entered in the record of rights through the Mukhtiarkar's office. A sale certificate from the revenue office confirming the seller's title is commonly asked for before registration. See <a href="/blog/property-transfer-sale-deed-sindh/">property transfer in Sindh</a> for the full sequence.</p>
<p>Abro Real Estate has handled 90 agricultural land sales around <a href="/areas/naudero/">Naudero</a>, <a href="/areas/ratodero/">Ratodero</a> and <a href="/areas/larkana/">Larkana</a>. <a href="/#contact">Ask us</a> what is available and at what price per acre.</p>
""",
        "faqs": [
            ("How is agricultural land measured in Sindh?", "In acres, jarebs and ghuntas. One acre is 40 ghuntas or 43,560 square feet. A jareb is commonly taken as half an acre in upper Sindh."),
            ("What is the most important thing to check when buying farmland?", "Water. Check the irrigation source, the land's position on the watercourse and its sanctioned turn, along with clear ownership in the record of rights."),
            ("What is a deh?", "A deh is a revenue village, the basic unit of the land record in Sindh. Every survey number belongs to a deh."),
            ("Can Abro Real Estate help me buy agricultural land near Larkana?", "Yes. We deal in agricultural land in and around Naudero, Ratodero and Larkana. Call or WhatsApp 0341 1284088."),
        ],
        "related": ["sindh-land-record-check-online", "marla-to-square-feet-sindh-land-units"],
    },
    {
        "slug": "property-transfer-sale-deed-sindh",
        "title": "Property Transfer in Sindh: The Sale Deed Process Step by Step",
        "h1": "Property Transfer in Sindh: How a Sale Deed Works",
        "desc": "How property is transferred in Sindh: agreement to sell, document checks, stamp duty and taxes, sale deed registration at the Sub-Registrar, and mutation.",
        "tag": "Paperwork",
        "image": "consultation",
        "answer": "Property in Sindh is transferred in five stages: <strong>an agreement to sell, verification of the seller's title, payment of stamp duty and taxes, registration of the sale deed at the Sub-Registrar's office, and mutation of the record in the buyer's name</strong>. The buyer becomes the owner when the sale deed is registered.",
        "body": """
<h2>Step 1: Agreement to sell</h2>
<p>Once the price is agreed, both sides sign a written agreement to sell, often called a bayana or sale agreement. It should state the full description of the property, the total price, the token paid, the dates for the remaining payments and the date by which the sale deed will be registered. An agreement to sell does not transfer ownership. It is a promise to complete the sale.</p>

<h2>Step 2: Verify the title</h2>
<p>Before paying more, the buyer checks the ownership record, the seller's identity and any loans or disputes. Our <a href="/blog/verify-property-before-buying-sindh/">verification checklist</a> lists what to look at.</p>

<h2>Step 3: Stamp duty, fees and taxes</h2>
<p>A sale deed is written on stamp paper of the required value, which in Sindh is issued through the e-stamping system. On top of stamp duty there are registration charges, and the Federal Board of Revenue collects advance income tax from both the buyer and the seller. The tax rates are different for people on the active taxpayer list and those who are not. All of these are worked out on the property's officially assessed value and they change with each budget, so ask the Sub-Registrar's office or a deed writer for the exact amounts before the day.</p>

<h2>Step 4: Registration of the sale deed</h2>
<p>The buyer and the seller appear in person before the <strong>Sub-Registrar</strong> of the area where the property is located, with:</p>
<ul>
<li>original CNICs and copies,</li>
<li>the seller's title documents,</li>
<li>the sale deed on stamp paper,</li>
<li>receipts for the duty and taxes,</li>
<li>passport-size photographs,</li>
<li>two witnesses with their CNICs.</li>
</ul>
<p>Both sides sign and give thumb impressions, and the deed is entered in the register. The balance of the price is normally paid at this point. The registered deed is returned to the buyer after processing and is the main proof of ownership.</p>

<h2>Step 5: Mutation</h2>
<p>After registration, the record must be updated. For land, an application goes to the Mukhtiarkar's office so the buyer's name is entered in the record of rights. For a city plot or house, the transfer is recorded with the development authority, municipality or housing scheme that keeps the file. Do not skip this step: until the record is updated, it still shows the old owner.</p>

<h2>Common mistakes</h2>
<ul>
<li>Paying the full price on an agreement to sell and never registering a deed.</li>
<li>Stating a lower price in the deed than was really paid, which weakens your position in any later dispute.</li>
<li>Leaving out a co-owner or heir who should have signed.</li>
<li>Forgetting the mutation after registration.</li>
</ul>
<p>Abro Real Estate stays with clients through every one of these steps in <a href="/areas/naudero/">Naudero</a>, <a href="/areas/larkana/">Larkana</a> and <a href="/areas/sukkur/">Sukkur</a>. <a href="/#contact">Get in touch</a> if you would like help.</p>
""",
        "faqs": [
            ("What is a sale deed?", "A sale deed is the registered document that transfers ownership of property from the seller to the buyer. In Sindh it is registered at the Sub-Registrar's office for the area where the property is located."),
            ("What is the difference between an agreement to sell and a sale deed?", "An agreement to sell is a promise to complete the sale on agreed terms. Ownership only passes when the sale deed is registered."),
            ("Who pays the taxes when property is sold in Sindh?", "By common practice the buyer pays stamp duty, registration charges and the buyer's advance tax, and the seller pays the seller's advance tax. The two sides can agree otherwise in writing."),
            ("What is mutation?", "Mutation is the updating of the official record so that it shows the buyer as the owner. It is done after the sale deed is registered."),
        ],
        "related": ["verify-property-before-buying-sindh", "sindh-land-record-check-online"],
    },
    {
        "slug": "rent-agreement-pakistan-house-shop",
        "title": "Rent Agreement in Pakistan: What to Include for a House or Shop",
        "h1": "Rent Agreement in Pakistan: What to Include",
        "desc": "What a rent agreement in Pakistan should contain for a house or shop: parties, rent, advance, term, increases, bills, repairs, notice and a simple format.",
        "tag": "Renting",
        "image": "about",
        "answer": "A rent agreement in Pakistan should state <strong>who the landlord and tenant are, the property's address, the monthly rent and due date, the security deposit, the term, the yearly increase, who pays which bills and repairs, the permitted use, and the notice period</strong>. It is written on stamp paper, signed by both sides and two witnesses, and many are made for 11 months at a time.",
        "body": """
<h2>What to put in the agreement</h2>
<ol>
<li><strong>Parties.</strong> Full names, fathers' names, CNIC numbers and addresses of the landlord and the tenant.</li>
<li><strong>Property.</strong> The full address and what is included, such as rooms, floors, parking and fittings.</li>
<li><strong>Rent.</strong> The monthly amount, the date it is due and how it will be paid.</li>
<li><strong>Security deposit.</strong> The amount, and when and on what conditions it is returned.</li>
<li><strong>Term.</strong> The start and end dates, and how the agreement can be renewed.</li>
<li><strong>Increase.</strong> The percentage by which rent rises on renewal.</li>
<li><strong>Bills.</strong> Who pays electricity, gas, water and any taxes on the property.</li>
<li><strong>Repairs.</strong> Usually the tenant handles day-to-day repairs and the landlord handles the structure.</li>
<li><strong>Use.</strong> Whether the premises are residential or commercial, and that the tenant may not sublet without written consent.</li>
<li><strong>Notice.</strong> How much notice either side must give to end the tenancy, commonly one month.</li>
<li><strong>Condition.</strong> A short list of fittings and their condition on the day the tenant moves in.</li>
</ol>

<h2>Simple format</h2>
<div class="table-wrap"><table>
<thead><tr><th>Clause</th><th>Example wording</th></tr></thead>
<tbody>
<tr><td>Parties</td><td>This agreement is made on [date] between [landlord's name, CNIC] and [tenant's name, CNIC].</td></tr>
<tr><td>Premises</td><td>The landlord lets the house/shop at [full address] to the tenant.</td></tr>
<tr><td>Term</td><td>The tenancy is for 11 months starting on [date].</td></tr>
<tr><td>Rent</td><td>The rent is Rs. [amount] per month, payable in advance by the 5th of each month.</td></tr>
<tr><td>Deposit</td><td>The tenant has paid Rs. [amount] as security, refundable on vacating after deduction of any dues or damage.</td></tr>
<tr><td>Bills</td><td>The tenant will pay electricity, gas and water bills during the tenancy.</td></tr>
<tr><td>Notice</td><td>Either party may end the tenancy by giving one month's written notice.</td></tr>
</tbody></table></div>

<h2>Extra points for shops</h2>
<ul>
<li>State the business that will be run and whether the tenant may change the shopfront or fit shutters, counters and signboards.</li>
<li>Agree who owns fixtures the tenant installs, and whether they are removed at the end.</li>
<li>Spell out the opening hours and loading arrangements if the shop is in a shared building.</li>
<li>Agree a longer term if the tenant is investing in the fit-out.</li>
</ul>

<h2>Is the agreement legally valid?</h2>
<p>Tenancies in Sindh are governed by the Sindh Rented Premises Ordinance, 1979. A written, signed and witnessed agreement on stamp paper is good evidence of what was agreed. Agreements are often made for 11 months because a lease for more than one year must be registered. For a long or high-value lease, register the agreement.</p>

<h2>Before you hand over the keys</h2>
<ul>
<li>Landlords: keep a copy of the tenant's CNIC, and complete tenant registration with the local police where it is required.</li>
<li>Tenants: confirm the person renting to you is the owner or has the owner's authority, and note the meter readings on day one.</li>
<li>Both: keep a signed copy each, and give receipts for every payment.</li>
</ul>
<p>Abro Real Estate has arranged 89 house rentals. If you need a tenant or a house for rent in <a href="/areas/larkana/">Larkana</a>, <a href="/areas/naudero/">Naudero</a> or <a href="/areas/sukkur/">Sukkur</a>, <a href="/#contact">contact us</a>.</p>
""",
        "faqs": [
            ("Why are rent agreements made for 11 months?", "Because a lease for more than one year must be registered. An 11-month agreement is quicker and cheaper to make, and it is renewed when it ends."),
            ("How much advance or security deposit is normal?", "It is agreed between landlord and tenant. A deposit equal to a few months' rent is common, with shops usually asking for more than houses."),
            ("Does a rent agreement need stamp paper?", "Yes. It is normally written on stamp paper and signed by the landlord, the tenant and two witnesses."),
            ("Which law covers renting in Sindh?", "The Sindh Rented Premises Ordinance, 1979 governs the relationship between landlords and tenants in Sindh."),
        ],
        "related": ["how-to-sell-property-at-a-fair-price", "verify-property-before-buying-sindh"],
    },
    {
        "slug": "how-to-sell-property-at-a-fair-price",
        "title": "How to Sell Your Property at a Fair Price in Larkana District",
        "h1": "How to Sell Your Property at a Fair Price",
        "desc": "A practical guide for owners selling a house, plot, shop or land in Larkana, Naudero or Sukkur: pricing, papers, presentation, finding genuine buyers and closing.",
        "tag": "Selling",
        "image": "selling",
        "answer": "To sell property at a fair price, <strong>get your papers in order first, price it against recent sales of similar property, present it well, deal only with serious buyers, and take payment through a bank at registration</strong>. Most sales that drag on are held up by missing documents or a price set by hope instead of the market.",
        "body": """
<h2>1. Put the papers in order</h2>
<p>Buyers pay more, and decide faster, when ownership is clear. Before you tell anyone the property is for sale:</p>
<ul>
<li>find the original title documents,</li>
<li>get a fresh copy of the ownership record,</li>
<li>complete any pending inheritance mutation and settle shares among the heirs,</li>
<li>clear property tax, land revenue and utility bills,</li>
<li>pay off or get a clearance for any loan against the property.</li>
</ul>

<h2>2. Set the price from real sales</h2>
<p>Ask what similar property nearby has actually sold for in the last few months, not what neighbours are asking. Work it out per square yard, per square foot or per acre so that you are comparing like with like. Leave a little room to negotiate, but an asking price far above the market keeps genuine buyers away.</p>

<h2>3. Present it well</h2>
<ul>
<li>Houses: clean, repair small faults, repaint if the walls are tired, and clear clutter.</li>
<li>Plots: cut the growth, mark the corners and make the access clear.</li>
<li>Land: be ready to show the boundaries, the watercourse and the last crop.</li>
<li>Take clear photographs in daylight.</li>
</ul>

<h2>4. Reach the right buyers</h2>
<p>In <a href="/areas/naudero/">Naudero</a>, <a href="/areas/ratodero/">Ratodero</a> and <a href="/areas/larkana/">Larkana</a>, most property still sells through people who know each other. A local agent with a list of active buyers will usually find a serious one faster than an advertisement, and will filter out time-wasters.</p>

<h2>5. Negotiate and close safely</h2>
<ul>
<li>Put the agreed terms in a written agreement to sell.</li>
<li>Take the token and later payments by cheque or pay order.</li>
<li>Hand over possession and original papers only when the full price is paid and the <a href="/blog/property-transfer-sale-deed-sindh/">sale deed is registered</a>.</li>
<li>Remember your own tax on the sale and keep the receipts.</li>
</ul>

<h2>How Abro Real Estate helps sellers</h2>
<p>Mukhtiar Ali has spent 15 years selling plots, houses, shops and agricultural land in this area. He will tell you honestly what your property is likely to fetch, bring genuine buyers and stay with you until the deed is registered. <a href="/#contact">Call or WhatsApp 0341 1284088</a>.</p>
""",
        "faqs": [
            ("How do I find the right price for my property?", "Compare it with recent actual sales of similar property in the same area, on a per square yard, square foot or acre basis. A local agent can tell you what has really sold."),
            ("What documents do I need to sell property in Sindh?", "Your original title documents, a current ownership record, your CNIC, proof that taxes and bills are paid, and clearance of any loan. For inherited property, the completed inheritance mutation."),
            ("When should I hand over possession?", "When the full price has been paid and the sale deed has been registered."),
            ("Should I sell through an agent?", "A good local agent brings serious buyers, advises on price and handles the paperwork with you. Choose one who is known in the area and explains the fee up front."),
        ],
        "related": ["property-transfer-sale-deed-sindh", "rent-agreement-pakistan-house-shop"],
    },
]
