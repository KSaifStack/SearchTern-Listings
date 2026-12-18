<div align="center">

<img src="https://raw.githubusercontent.com/KSaifStack/SearchTern/main/frontend/src/assets/Logo.png" alt="SearchTern Logo" width="200"/>

# SearchTern

### The all-in-one internship platform for college students

[![Website](https://img.shields.io/badge/Visit-SearchTern.com-1D9E75?style=for-the-badge)](https://searchtern.net/)
[![Listings](https://img.shields.io/badge/Internships-17,560-blue?style=for-the-badge)](https://github.com/KSaifStack/SearchTern-Listings)
[![Updated](https://img.shields.io/badge/Updated-December%2018,%202026-orange?style=for-the-badge)](https://github.com/KSaifStack/SearchTern-Listings)

</div>

---

> 🎓 **17,560 internships & new grad roles** refreshed on a schedule from public ATS job boards and community sources.
> Finding an internship has never been harder — students are sending 500–1000+ applications just to land one.
> SearchTern breaks that cycle. [**Start your search →**](https://searchtern.net/)

---

### 🌍 Browse by Country

| Country | Listings | Share |
|---------|----------|-------|
| [🇺🇸 United States](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/US.md) | 15,612 | 88.9% |
| [🇨🇦 Canada](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/CA.md) | 1,441 | 8.2% |
| [🇬🇧 United Kingdom](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/GB.md) | 685 | 3.9% |
| [🇮🇳 India](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/IN.md) | 624 | 3.6% |
| [🇸🇬 Singapore](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/SG.md) | 501 | 2.9% |
| [🇩🇪 Germany](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/DE.md) | 263 | 1.5% |
| [🇫🇷 France](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/FR.md) | 229 | 1.3% |
| [🇳🇱 Netherlands](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/NL.md) | 199 | 1.1% |
| [🇮🇹 Italy](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/IT.md) | 175 | 1.0% |
| [🇪🇸 Spain](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/ES.md) | 168 | 1.0% |
| [🇨🇭 Switzerland](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/CH.md) | 126 | 0.7% |
| [🇵🇱 Poland](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/PL.md) | 118 | 0.7% |
| [🇲🇽 Mexico](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/MX.md) | 110 | 0.6% |
| [🇮🇪 Ireland](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/IE.md) | 104 | 0.6% |
| [🇦🇺 Australia](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/AU.md) | 84 | 0.5% |
| [🇧🇷 Brazil](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/BR.md) | 80 | 0.5% |
| [🇨🇿 Czech Republic](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/CZ.md) | 59 | 0.3% |
| [🇯🇵 Japan](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/JP.md) | 54 | 0.3% |
| [🇧🇪 Belgium](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/BE.md) | 46 | 0.3% |
| [🇸🇪 Sweden](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/SE.md) | 44 | 0.3% |
| [🇷🇴 Romania](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/RO.md) | 33 | 0.2% |
| [🇵🇹 Portugal](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/PT.md) | 22 | 0.1% |
| [🇦🇹 Austria](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/AT.md) | 21 | 0.1% |
| [🇩🇰 Denmark](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/DK.md) | 18 | 0.1% |
| [🇫🇮 Finland](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/FI.md) | 15 | 0.1% |
| [🇱🇺 Luxembourg](https://github.com/KSaifStack/searchtern-listings/blob/main/countries/LU.md) | 14 | 0.1% |



---

### 🛠️ How it works

SearchTern merges three feeds into one deduplicated list:

1. **ATS scrapers** — [**jobhive**](https://github.com/stapply-ai/ats-scrapers) by [Stapply](https://data.stapply.ai)
   pulls roles straight from 45 ATS platforms (Greenhouse, Lever, Ashby, Workday & 41 more) where
   companies actually post. No LinkedIn reposts. No duplicates.
2. **Board probes** — our own scraper hits big-tech boards jobhive misses (Workday CXS sites,
   SmartRecruiters, and a handful of direct Greenhouse/Lever/Ashby boards).
3. **Community feeds** — Simplify / speedyapply / zapply internship lists, the lilguy live feed,
   SkillExchange, EchoJobs, plus Indeed, ZipRecruiter & Google results via JobSpy.

Every row is filtered to internships & new-grad roles, deduplicated, and pruned to the last 60 days.
The light tier refreshes hourly; the full run every 4 hours.

The **H-1B** column comes from federal filing data: `role` means the company filed H-1B
labor-condition applications for this job title, `company` means it sponsors H-1B but not for
this exact title, and blank means no signal. Full employer and job-title data lives in
[pages/h1b.json](https://raw.githubusercontent.com/KSaifStack/SearchTern-Listings/main/pages/h1b.json).

**Machine-readable feeds:** [full feed](https://github.com/KSaifStack/SearchTern-Listings/releases/download/feed-latest/searchtern-b087833c4e2706fe.json) ·
[15-minute fast lane](https://raw.githubusercontent.com/KSaifStack/SearchTern-Listings/main/pages/priority.json) ·
[H-1B sponsorship data](https://raw.githubusercontent.com/KSaifStack/SearchTern-Listings/main/pages/h1b.json) ·
[RSS (newest 200)](https://raw.githubusercontent.com/KSaifStack/SearchTern-Listings/main/pages/feed.xml).
Agents can query the same data through the bundled MCP server (`Listings/searchtern_mcp.py`:
`search_jobs`, `get_job`, `recent_jobs`, `company_jobs`, `company_profile`, `stats` — free-text
search over descriptions, structured filters, and paginated results).

> jobhive does the heavy lifting — if you find it useful, ⭐ [stapply-ai/ats-scrapers](https://github.com/stapply-ai/ats-scrapers)

---

**Page 1 of 37**

[Next page →](https://github.com/KSaifStack/SearchTern-Listings/blob/main/pages/README-2.md)

<table style="width:100%; table-layout:fixed; border-collapse:collapse;">
<colgroup>
<col style="width:14%">
<col style="width:42%">
<col style="width:22%">
<col style="width:8%">
<col style="width:8%">
<col style="width:6%">
</colgroup>
<thead>
<tr>
<th style="text-align:left; white-space:normal;">Company</th>
<th style="text-align:left; white-space:normal;">Role</th>
<th style="text-align:left; white-space:normal;">Location</th>
<th style="text-align:center; white-space:normal;">Application</th>
<th style="text-align:center; white-space:normal;">Age</th>
<th style="text-align:center; white-space:normal;">H-1B</th>
</tr>
</thead>
<tbody>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/SAPITBusinessSysteme/744000167660488" title="Sap It Business Systeme"><strong>Sap It Business S...</strong></a></td>
<td title="Working Student (f/m/d) - Infrastructure Services Projects" style="word-break:break-word; overflow-wrap:anywhere;">Working Student (f/m/d) - Infrastructure Serv...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Walldorf<br>BW<br>DE</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/SAPITBusinessSysteme/744000167660488" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.atsginc.com/us/en/job/OMNIQ004725"><strong>ATSG</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Quality Assurance Auditor - Entry Level</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">TULSA<br>Oklahoma<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.atsginc.com/us/en/job/OMNIQ004725" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.atsginc.com/us/en/job/ATIIN005114">↳ <strong>ATSG</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">ATI Inventory Control Analyst Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Wilmington<br>Ohio<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.atsginc.com/us/en/job/ATIIN005114" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.atsginc.com/us/en/job/RISKA005189">↳ <strong>ATSG</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Risk Analyst Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Wilmington<br>Ohio<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.atsginc.com/us/en/job/RISKA005189" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.atsginc.com/us/en/job/ATGIN005134">↳ <strong>ATSG</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Atg Intern Cybersecurity</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Wilmington<br>Ohio<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.atsginc.com/us/en/job/ATGIN005134" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.atsginc.com/us/en/job/ATGIN005135">↳ <strong>ATSG</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Atg Intern Data Analytics AI</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Wilmington<br>Ohio<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.atsginc.com/us/en/job/ATGIN005135" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.atsginc.com/us/en/job/AMESM005173">↳ <strong>ATSG</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">MECH ENGINEER INTERN - Airborne ILN</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Wilmington<br>Ohio<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.atsginc.com/us/en/job/AMESM005173" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.atsginc.com/us/en/job/ATGIN005202">↳ <strong>ATSG</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Atg Intern Enterprise Data Analytics</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Wilmington<br>Ohio<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.atsginc.com/us/en/job/ATGIN005202" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.uth.tmc.edu/us/en/job/260002S7"><strong>Uthealth Houston</strong></a></td>
<td title="Research Assistant I (Part-Time) - McWilliams School of Biomedical Informatics" style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant I (Part-Time) - McWilliams...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Texas Medical Center-Houston<br>Texas<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.uth.tmc.edu/us/en/job/260002S7" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.uth.tmc.edu/us/en/job/260002QP">↳ <strong>Uthealth Houston</strong></a></td>
<td title="Research Assistant I - Center for Interventional Psychiatry" style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant I - Center for Interventio...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Houston<br>Texas<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.uth.tmc.edu/us/en/job/260002QP" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.uth.tmc.edu/us/en/job/260002PM">↳ <strong>Uthealth Houston</strong></a></td>
<td title="Research Assistant I (Part Time) - McWilliams School of Biomedical Informatics" style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant I (Part Time) - McWilliams...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Texas Medical Center-Houston<br>Texas<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.uth.tmc.edu/us/en/job/260002PM" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.uth.tmc.edu/us/en/job/260002GZ">↳ <strong>Uthealth Houston</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant II - Neurobiology &amp; Anatomy</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Texas Medical Center-Houston<br>Texas<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.uth.tmc.edu/us/en/job/260002GZ" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.uth.tmc.edu/us/en/job/260002D0">↳ <strong>Uthealth Houston</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant II - Neurosurgery</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Texas Medical Center-Houston<br>Texas<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.uth.tmc.edu/us/en/job/260002D0" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.uth.tmc.edu/us/en/job/2600029C">↳ <strong>Uthealth Houston</strong></a></td>
<td title="Research Assistant II (IMM- The Brown Foundation Institute of Molecular Medicine)" style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant II (IMM- The Brown Foundat...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Texas Medical Center-Houston<br>Texas<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.uth.tmc.edu/us/en/job/2600029C" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.uth.tmc.edu/us/en/job/26000286">↳ <strong>Uthealth Houston</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant I (CHI)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Texas Medical Center-Houston<br>Texas<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.uth.tmc.edu/us/en/job/26000286" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.uth.tmc.edu/us/en/job/2600026C">↳ <strong>Uthealth Houston</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant I/II - School of Dentistry</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Houston<br>Texas<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.uth.tmc.edu/us/en/job/2600026C" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.uth.tmc.edu/us/en/job/2600021V">↳ <strong>Uthealth Houston</strong></a></td>
<td title="Research Assistant I/II/III - Pediatrics Research" style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant I/II/III - Pediatrics Rese...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Texas Medical Center-Houston<br>Texas<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.uth.tmc.edu/us/en/job/2600021V" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.uth.tmc.edu/us/en/job/260001W1">↳ <strong>Uthealth Houston</strong></a></td>
<td title="Research Assistant I (Night Shift) - Center for Translational Injury Research" style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant I (Night Shift) - Center f...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Texas Medical Center-Houston<br>Texas<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.uth.tmc.edu/us/en/job/260001W1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.uth.tmc.edu/us/en/job/260001J4">↳ <strong>Uthealth Houston</strong></a></td>
<td title="Research Assistant/Associate/Full Professor - Ophthalmology and Visual Science, McGovern Medical School" style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant/Associate/Full Professor -...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Texas<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.uth.tmc.edu/us/en/job/260001J4" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/helicon/bdbce77f-c5cf-4601-bd5c-4743d7942bd8"><strong>Helicon</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Associate Engineer (New Grad)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Los Angeles (Torrance)</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/helicon/bdbce77f-c5cf-4601-bd5c-4743d7942bd8" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/CityOfNewYork/3743990017505111"><strong>City of New York</strong></a></td>
<td title="IT Application Development Research Assistant, Bureau of IT Application and Platform Engineering" style="word-break:break-word; overflow-wrap:anywhere;">IT Application Development Research Assistant...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Long Island City<br>NY<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/CityOfNewYork/3743990017505111" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/CityOfNewYork/3743990017505176">↳ <strong>City of New York</strong></a></td>
<td title="IT Product Specialist Research Assistant, Bureau of Enterprise Technology Business Solutions" style="word-break:break-word; overflow-wrap:anywhere;">IT Product Specialist Research Assistant, Bur...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Long Island City<br>NY<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/CityOfNewYork/3743990017505176" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.flylevel.com/jobs/8901675-commercial-performance-analyst-intern"><strong>Level</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Commercial Performance Analyst Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Viladecans<br>Spain</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.flylevel.com/jobs/8901675-commercial-performance-analyst-intern" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.siemens-healthineers.com/global/en/job/P-102138"><strong>Siemens Healthineers</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Process Engineering Intern - Helium Recovery</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Eynsham<br>England<br>United Kingdom</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.siemens-healthineers.com/global/en/job/P-102138" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.bugaboo.com/jobs/8901435-visual-packaging-design-intern"><strong>Bugaboo Group</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Visual &amp; Packaging Design Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Amsterdam<br>Netherlands</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.bugaboo.com/jobs/8901435-visual-packaging-design-intern" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://skinf.keka.com/careers/jobdetails/93576"><strong>Skandhanshi Group</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Graduate Engineer Trainee</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Kadapa<br>AP<br>India</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://skinf.keka.com/careers/jobdetails/93576" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/kpn/744000167642610"><strong>KPN</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Internship Shape the Future of Mobile Networks</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Rotterdam<br>ZH<br>NL</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/kpn/744000167642610" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/wavestone1/744000167636264"><strong>Wavestone</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Cybersecurity - Consultant Internship 6 months</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Brussels<br>Brussels Hoofdstedelijk Gewest<br>Belgium</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/wavestone1/744000167636264" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">Today</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/deloittenetherlands/744000167629812"><strong>Deloitte Netherlands</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Thesis Intern Trustworthy AI</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Amsterdam<br>NH<br>NL</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/deloittenetherlands/744000167629812" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://tvsnext.keka.com/careers/jobdetails/150395"><strong>Tvs Next</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Data &amp;AI Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Chennai<br>TN<br>India</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://tvsnext.keka.com/careers/jobdetails/150395" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/ramboll3/744000167622339"><strong>Ramboll</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Graduate Engineer - Tunnels &amp; Underground Space</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Leeds<br>Kingdom</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/ramboll3/744000167622339" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/HarvardUniversity/3743990017502437"><strong>Harvard University</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant I Lab</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Cambridge<br>MA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/HarvardUniversity/3743990017502437" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/HarvardUniversity/3743990017502516">↳ <strong>Harvard University</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant II Lab</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Cambridge<br>MA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/HarvardUniversity/3743990017502516" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.allianz.com/us/en/job/109140"><strong>Allianz</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Ops WFM Forecasting Analyst Intern F/M</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Saint-Ouen<br>Seine-Saint-Denis<br>France</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.allianz.com/us/en/job/109140" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/natixisinportugal/744000167610739"><strong>Natixis In Portugal</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">IT Intern | Natixis Trainee Program 2027 S1</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Moscavide<br>Lisbon District<br>Portugal</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/natixisinportugal/744000167610739" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://stmicroelectronics.eightfold.ai/careers/job/563637173879198"><strong>Stmicroelectronics</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Data Scientist (Intern)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Catania<br>Sicily<br>Italy</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://stmicroelectronics.eightfold.ai/careers/job/563637173879198" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996478040078"><strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Design Engineer Asc - Early Career</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Fort Worth<br>TX<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996478040078" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/sgs/744000167598929"><strong>SGS</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">IT Intern - IT Helpdesk</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Shah Alam<br>Selangor<br>Malaysia</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/sgs/744000167598929" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.open.gov.sg/o/software-engineering-intern-summer-2027" title="Open Government Products"><strong>Open Government P...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Software Engineering Intern (Summer 2027)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Singapore<br>Central Singapore<br>Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.open.gov.sg/o/software-engineering-intern-summer-2027" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/BoschGroup/744000167596321"><strong>Bosch Group</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AI-Native Software Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Tranås<br>Jönköpings län<br>Sweden</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/BoschGroup/744000167596321" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://ergode.keka.com/careers/jobdetails/149292"><strong>Ergode</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Hardware Networking Intern - Andheri</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Andheri<br>MH<br>India</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://ergode.keka.com/careers/jobdetails/149292" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://beex.breezy.hr/p/d22a2bb693a2-industrial-design-intern"><strong>BEEX</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Industrial Design Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://beex.breezy.hr/p/d22a2bb693a2-industrial-design-intern" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://talents.hikma.com/us/en/job/13090"><strong>Hikma</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern - Software Engineer, IT Manufacturing Ops</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Columbus<br>Ohio<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://talents.hikma.com/us/en/job/13090" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://talents.hikma.com/us/en/job/13080">↳ <strong>Hikma</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern -Quality Assurance</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Columbus<br>Ohio<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://talents.hikma.com/us/en/job/13080" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://talents.hikma.com/us/en/job/13079">↳ <strong>Hikma</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern -Process &amp; Combination Products</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Columbus<br>Ohio<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://talents.hikma.com/us/en/job/13079" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://talents.hikma.com/us/en/job/13084">↳ <strong>Hikma</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern -Research &amp; Development</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Columbus<br>Ohio<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://talents.hikma.com/us/en/job/13084" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://ericsson.eightfold.ai/careers/job/563121777143101"><strong>Ericsson</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">New Grad-Power Amplifier Developer-CD</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Chengdu<br>Sichuan<br>China</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://ericsson.eightfold.ai/careers/job/563121777143101" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/drreddyslaboratorieslimited/744000167594998" title="Dr Reddy S Laboratories Limited"><strong>Dr Reddy S Labora...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">design intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Hyderabad<br>TS<br>IN</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/drreddyslaboratorieslimited/744000167594998" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/PHONEPELIMITED/1000000000008818"><strong>Phonepe Limited</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Visual Design Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Bengaluru<br>Karnataka<br>IN</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/PHONEPELIMITED/1000000000008818" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/PHONEPELIMITED/1000000000008812">↳ <strong>Phonepe Limited</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Product Design Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Bengaluru<br>Karnataka<br>IN</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/PHONEPELIMITED/1000000000008812" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.apple.com/en-us/details/200698698/ai-developer-intern-llm">🔥 <strong>Apple</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AI Developer Intern - LLM</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Shanghai</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.apple.com/en-us/details/200698698/ai-developer-intern-llm" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://infineon.eightfold.ai/careers/job/563808972532797" title="Infineon Technologies"><strong>Infineon Technolo...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Strategy Analyst Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Shanghai<br>Shanghai<br>China</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://infineon.eightfold.ai/careers/job/563808972532797" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/pilmicofoodscorporation/744000167592059" title="Pilmico Foods Corporation"><strong>Pilmico Foods Cor...</strong></a></td>
<td title="QA Analyst, Chemical Engineer, Chemical Technician, Chemist (Pooling)" style="word-break:break-word; overflow-wrap:anywhere;">QA Analyst, Chemical Engineer, Chemical Techn...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Iligan City<br>Northern Mindanao<br>Philippines</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/pilmicofoodscorporation/744000167592059" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/BoschGroup/744000167591909"><strong>Bosch Group</strong></a></td>
<td title="Intern, Workshop Network Development &amp; Digital Excellence" style="word-break:break-word; overflow-wrap:anywhere;">Intern, Workshop Network Development &amp; Digita...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Singapore<br>Singapore<br>Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/BoschGroup/744000167591909" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://portal.careers.hsbc.com/careers/job/563774612833993"><strong>HSBC</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern - Cyber Security</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Colombo<br>Western<br>Sri Lanka</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://portal.careers.hsbc.com/careers/job/563774612833993" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477727966"><strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">College Student - Technical - Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Mt Laurel Township<br>NJ<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477727966" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers-walterpmoore.icims.com/jobs/5564/engineering-intern---structural/job?in_iframe=1"><strong>Walter P Moore</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Engineering Intern - Structural</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Bengaluru | IN-GJ-Ahmedabad | IN-Pune<br>KA<br>IN</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers-walterpmoore.icims.com/jobs/5564/engineering-intern---structural/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/vessl-ai/da4c88ba-0d35-4117-8c9e-f560cd8776ed"><strong>Vessl Ai</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AI Infrastructure Business Development (Intern)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Seoul</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/vessl-ai/da4c88ba-0d35-4117-8c9e-f560cd8776ed" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996478490866"><strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Aeronautical Engineer - Early Career</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Marietta<br>GA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996478490866" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.apple.com/en-us/details/200697655/reliability-engineer-intern">🔥 <strong>Apple</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Reliability Engineer Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Shenzhen</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.apple.com/en-us/details/200697655/reliability-engineer-intern" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/Antares/08f923d7-9989-4e4e-8e45-81dbfb95e483"><strong>Antares</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Systems Engineering Intern - Summer 2027</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Los Angeles</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/Antares/08f923d7-9989-4e4e-8e45-81dbfb95e483" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/handshake/6741d7db-47e5-4ccf-835c-0abb2d03d774"><strong>Handshake</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Software Engineer Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">San Francisco<br>CA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/handshake/6741d7db-47e5-4ccf-835c-0abb2d03d774" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://talents.hikma.com/us/en/job/13074"><strong>Hikma</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern -Clinical Research &amp; Development</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Columbus<br>Ohio<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://talents.hikma.com/us/en/job/13074" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/pilmicofoodscorporation/744000167538889" title="Pilmico Foods Corporation"><strong>Pilmico Foods Cor...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Software Engineer Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Makati<br>Metro Manila<br>Philippines</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/pilmicofoodscorporation/744000167538889" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://statestreet.wd1.myworkdayjobs.com/global/job/Quincy-Massachusetts/Full-Stack-Development-Intern--Full-time-Internship--Jan---June-2027-_R-801232"><strong>State Street</strong></a></td>
<td title="Full Stack Development Intern, Full-time Internship (Jan - June 2027)" style="word-break:break-word; overflow-wrap:anywhere;">Full Stack Development Intern, Full-time Inte...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Quincy<br>Massachusetts</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://statestreet.wd1.myworkdayjobs.com/global/job/Quincy-Massachusetts/Full-Stack-Development-Intern--Full-time-Internship--Jan---June-2027-_R-801232" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://micron.wd1.myworkdayjobs.com/external/job/MSB-Singapore/Intern---Product-Development-Engineer_JR108915"><strong>Micron</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern - Product Development Engineer</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">MSB<br>Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://micron.wd1.myworkdayjobs.com/external/job/MSB-Singapore/Intern---Product-Development-Engineer_JR108915" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://hitachi.wd1.myworkdayjobs.com/hitachi/job/Chongqing-China/Training-digital-platform-intern_R0155439"><strong>Hitachi</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Training digital platform intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Chongqing<br>China</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://hitachi.wd1.myworkdayjobs.com/hitachi/job/Chongqing-China/Training-digital-platform-intern_R0155439" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://ntu.wd3.myworkdayjobs.com/careers/job/NTU-Main-Campus-Singapore/Research-Assistant--Natural-Sciences---Science-Education-Department---NIE-_R00026740" title="Nanyang Technological University"><strong>Nanyang Technolog...</strong></a></td>
<td title="Research Assistant (Natural Sciences &amp; Science Education Department) [NIE]" style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant (Natural Sciences &amp; Scienc...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">NTU Main Campus<br>Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://ntu.wd3.myworkdayjobs.com/careers/job/NTU-Main-Campus-Singapore/Research-Assistant--Natural-Sciences---Science-Education-Department---NIE-_R00026740" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://ntu.wd3.myworkdayjobs.com/careers/job/NTU-Main-Campus-Singapore/Research-Assistant--Paleoseismology---Neotectonics-_R00026735" title="Nanyang Technological University">↳ <strong>Nanyang Technolog...</strong></a></td>
<td title="Research Assistant (Paleoseismology &amp; Neotectonics)" style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant (Paleoseismology &amp; Neotect...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">NTU Main Campus<br>Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://ntu.wd3.myworkdayjobs.com/careers/job/NTU-Main-Campus-Singapore/Research-Assistant--Paleoseismology---Neotectonics-_R00026735" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://ntu.wd3.myworkdayjobs.com/careers/job/NTU-Main-Campus-Singapore/Research-Assistant--Centre-for-Research-in-Pedagogy-and-Practice---NIE-_R00026736-1" title="Nanyang Technological University">↳ <strong>Nanyang Technolog...</strong></a></td>
<td title="Research Assistant (Centre for Research in Pedagogy and Practice) [NIE]" style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant (Centre for Research in Pe...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">NTU Main Campus<br>Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://ntu.wd3.myworkdayjobs.com/careers/job/NTU-Main-Campus-Singapore/Research-Assistant--Centre-for-Research-in-Pedagogy-and-Practice---NIE-_R00026736-1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://marmon.wd501.myworkdayjobs.com/marmon_careers/job/Karnataka-IN/Graduate-Engineering-Trainee_JR0000047598"><strong>Marmon</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Graduate Engineering Trainee</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Karnataka<br>IN</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://marmon.wd501.myworkdayjobs.com/marmon_careers/job/Karnataka-IN/Graduate-Engineering-Trainee_JR0000047598" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://flir.wd1.myworkdayjobs.com/flircareers/job/Spain--Sevilla-TDY/Characterization-Engineer-Intern_REQ38386"><strong>FLIR</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Characterization Engineer Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Spain- Sevilla (TDY)</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://flir.wd1.myworkdayjobs.com/flircareers/job/Spain--Sevilla-TDY/Characterization-Engineer-Intern_REQ38386" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://eraneos.wd3.myworkdayjobs.com/Eraneos_External_Career_Site/job/Zurich/Einstieg-in-die-Beratung-fr-Hochschulabgnger-innen--80-100---all-genders-_JR100052"><strong>Eraneos</strong></a></td>
<td title="Business &amp; Technology Analyst / Consultant (Entry Level)" style="word-break:break-word; overflow-wrap:anywhere;">Business &amp; Technology Analyst / Consultant (E...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Zurich | Bern</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://eraneos.wd3.myworkdayjobs.com/Eraneos_External_Career_Site/job/Zurich/Einstieg-in-die-Beratung-fr-Hochschulabgnger-innen--80-100---all-genders-_JR100052" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://flir.wd1.myworkdayjobs.com/flircareers/job/Spain--Sevilla-TDY/Analog-Mixed-Signal-Design-Intern_REQ38391"><strong>FLIR</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Analog Mixed Signal Design Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Spain- Sevilla (TDY)</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://flir.wd1.myworkdayjobs.com/flircareers/job/Spain--Sevilla-TDY/Analog-Mixed-Signal-Design-Intern_REQ38391" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://gevernova.wd5.myworkdayjobs.com/vernova_externalsite/job/SuZhou/AI-Partner-Assistant-Intern_R5062212-2"><strong>Ge Vernova</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AI Partner Assistant Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">SuZhou</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://gevernova.wd5.myworkdayjobs.com/vernova_externalsite/job/SuZhou/AI-Partner-Assistant-Intern_R5062212-2" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://ensigninfosecurity.wd3.myworkdayjobs.com/ensign_careers/job/Singapore/Security-Intern_JOBREQ-0003755"><strong>Ensign Infosecurity</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Security Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://ensigninfosecurity.wd3.myworkdayjobs.com/ensign_careers/job/Singapore/Security-Intern_JOBREQ-0003755" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://flir.wd1.myworkdayjobs.com/flircareers/job/Spain--Sevilla-TDY/Analog-Mixed-Signal-Design-Engineer-Intern_REQ38390"><strong>FLIR</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Analog Mixed Signal Design Engineer Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Spain- Sevilla (TDY)</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://flir.wd1.myworkdayjobs.com/flircareers/job/Spain--Sevilla-TDY/Analog-Mixed-Signal-Design-Engineer-Intern_REQ38390" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://barrywehmiller.wd1.myworkdayjobs.com/BWConfidential/job/Wedel-Germany/Intern-Engineering_R023877"><strong>Barry Wehmiller</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern Engineering</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Wedel<br>Germany</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://barrywehmiller.wd1.myworkdayjobs.com/BWConfidential/job/Wedel-Germany/Intern-Engineering_R023877" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.fisglobal.com/us/en/job/JR0311683"><strong>FIS</strong></a></td>
<td title="Analyst I, Production Support - Windows, Cloud(Azure/AWS)- 24/7 - Rotational shift" style="word-break:break-word; overflow-wrap:anywhere;">Analyst I, Production Support - Windows, Clou...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Pune<br>Mahārāshtra<br>India</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.fisglobal.com/us/en/job/JR0311683" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nxp.wd116.myworkdayjobs.com/careers/job/Kuala-Lumpur/Entry-Level-Business-Intelligence-Engineer--AI-Enabled-_R-10068393-1"><strong>Nxp Semiconductors</strong></a></td>
<td title="Entry Level Business Intelligence Engineer (AI-Enabled)" style="word-break:break-word; overflow-wrap:anywhere;">Entry Level Business Intelligence Engineer (A...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Kuala Lumpur</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nxp.wd116.myworkdayjobs.com/careers/job/Kuala-Lumpur/Entry-Level-Business-Intelligence-Engineer--AI-Enabled-_R-10068393-1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://sysco.wd5.myworkdayjobs.com/syscocareers/job/Sysco-LABS-----Sri-Lanka/Intern---DevOps_R277563"><strong>Sysco</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern - DevOps</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Sysco LABS  -  Sri Lanka</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://sysco.wd5.myworkdayjobs.com/syscocareers/job/Sysco-LABS-----Sri-Lanka/Intern---DevOps_R277563" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://career2.successfactors.eu/sfcareer/jobreqcareer?jobId=790030&amp;company=Ericsson"><strong>Ericsson</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">New Grad-Power Amplifier Developer-CD</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Sichuan<br>China</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://career2.successfactors.eu/sfcareer/jobreqcareer?jobId=790030&amp;company=Ericsson" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://marvell.wd1.myworkdayjobs.com/MarvellCareers2/job/IN---Bangalore/Assembly-and-Test-Capacity-Planning-Intern_2603817" title="Marvell Marvellcareers2"><strong>Marvell Marvellca...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Assembly and Test Capacity Planning Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">IN - Bangalore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://marvell.wd1.myworkdayjobs.com/MarvellCareers2/job/IN---Bangalore/Assembly-and-Test-Capacity-Planning-Intern_2603817" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://marvell.wd1.myworkdayjobs.com/MarvellCareers2/job/Bangalore/Design-Verification-Intern---Master-s-Degree_2603753" title="Marvell Marvellcareers2">↳ <strong>Marvell Marvellca...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Design Verification Intern - Master&#x27;s Degree</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Bangalore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://marvell.wd1.myworkdayjobs.com/MarvellCareers2/job/Bangalore/Design-Verification-Intern---Master-s-Degree_2603753" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://rollsroyce.wd3.myworkdayjobs.com/Intern_Graduate/job/Pune/Intern--Software-Development-and-Data-Science_JR6163431" title="Rolls Royce Intern Graduate"><strong>Rolls Royce Inter...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern- Software Development and Data Science</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Pune</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://rollsroyce.wd3.myworkdayjobs.com/Intern_Graduate/job/Pune/Intern--Software-Development-and-Data-Science_JR6163431" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://kearney.wd504.myworkdayjobs.com/External/job/Johannesburg/Kearney-Business-Analyst-Intern-Winter-2027_JR100668"><strong>Kearney</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Kearney Business Analyst Intern Winter 2027</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Johannesburg</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://kearney.wd504.myworkdayjobs.com/External/job/Johannesburg/Kearney-Business-Analyst-Intern-Winter-2027_JR100668" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.statestreet.com/global/en/job/R-801232"><strong>State Street</strong></a></td>
<td title="Full Stack Development Intern, Full-time Internship (Jan - June 2027)" style="word-break:break-word; overflow-wrap:anywhere;">Full Stack Development Intern, Full-time Inte...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Quincy<br>Massachusetts<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.statestreet.com/global/en/job/R-801232" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://surbanajurong.wd3.myworkdayjobs.com/careersatsmec/job/Sydney/Job-Posting-Title-Graduate-Engineer---Roads---Highways--Materials-_JR120172"><strong>Surbana Jurong</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Graduate Engineer - Roads &amp; Highways (Materials)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Sydney</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://surbanajurong.wd3.myworkdayjobs.com/careersatsmec/job/Sydney/Job-Posting-Title-Graduate-Engineer---Roads---Highways--Materials-_JR120172" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://surbanajurong.wd3.myworkdayjobs.com/careersatsmec/job/Melbourne/Undergraduate-Engineer---Irrigation_JR120390">↳ <strong>Surbana Jurong</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Undergraduate Engineer - Irrigation</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Melbourne</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://surbanajurong.wd3.myworkdayjobs.com/careersatsmec/job/Melbourne/Undergraduate-Engineer---Irrigation_JR120390" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://uq.wd3.myworkdayjobs.com/uqcareers/job/St-Lucia-Campus/Data-and-Research-Infrastructure-Intern---Identified-s105_R-71756-1" title="The University Of Queensland"><strong>The University Of...</strong></a></td>
<td title="Data and Research Infrastructure Intern - Identified s105" style="word-break:break-word; overflow-wrap:anywhere;">Data and Research Infrastructure Intern - Ide...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">St Lucia Campus</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://uq.wd3.myworkdayjobs.com/uqcareers/job/St-Lucia-Campus/Data-and-Research-Infrastructure-Intern---Identified-s105_R-71756-1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.marsh.com/global/en/job/R_372795"><strong>Marsh</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern - Data Science</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Mumbai<br>India</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.marsh.com/global/en/job/R_372795" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://amgen.wd1.myworkdayjobs.com/careers/job/India---Hyderabad/Undergrad-Intern-Commercial-Data-Science_R-263911"><strong>Amgen</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Undergrad Intern Commercial Data Science</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">India - Hyderabad</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://amgen.wd1.myworkdayjobs.com/careers/job/India---Hyderabad/Undergrad-Intern-Commercial-Data-Science_R-263911" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://maxine.wd3.myworkdayjobs.com/Maxis-Early-Careers/job/Menara-Maxis/AI---Data-Analytics-Intern_JR13991"><strong>Maxis</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AI &amp; Data Analytics Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Menara Maxis</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://maxine.wd3.myworkdayjobs.com/Maxis-Early-Careers/job/Menara-Maxis/AI---Data-Analytics-Intern_JR13991" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://maxine.wd3.myworkdayjobs.com/Maxis-Early-Careers/job/Menara-Maxis/Data-Engineering--Reporting--Intern_JR13990">↳ <strong>Maxis</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Data Engineering (Reporting) Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Menara Maxis</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://maxine.wd3.myworkdayjobs.com/Maxis-Early-Careers/job/Menara-Maxis/Data-Engineering--Reporting--Intern_JR13990" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://mdlz.wd3.myworkdayjobs.com/external/job/Montornes-Spain/Taste-the-Future---Process-Engineer-Intern---Montornes--Spain_R-180345" title="Mondelez International"><strong>Mondelez Internat...</strong></a></td>
<td title="Taste the Future - Process Engineer Intern - Montornes, Spain" style="word-break:break-word; overflow-wrap:anywhere;">Taste the Future - Process Engineer Intern - ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Montornes<br>Spain</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://mdlz.wd3.myworkdayjobs.com/external/job/Montornes-Spain/Taste-the-Future---Process-Engineer-Intern---Montornes--Spain_R-180345" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://gsknch.wd3.myworkdayjobs.com/GSKCareers/job/Switzerland---Nyon/Operational-Excellence-Analyst-Intern_548708"><strong>Haleon</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Operational Excellence Analyst Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Switzerland - Nyon</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://gsknch.wd3.myworkdayjobs.com/GSKCareers/job/Switzerland---Nyon/Operational-Excellence-Analyst-Intern_548708" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://ecolab.wd1.myworkdayjobs.com/ecolab_external/job/ARE---Dubai---Dubai/Engineering-Intern_R00311274"><strong>Ecolab</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">ARE - Dubai - Dubai</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://ecolab.wd1.myworkdayjobs.com/ecolab_external/job/ARE---Dubai---Dubai/Engineering-Intern_R00311274" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://uobgroup.wd3.myworkdayjobs.com/UOBExternal/job/Central-Region-City-Area/Group-Technology---Operations-Intern--Jan---Aug-2027-_JR103169"><strong>United Overseas Bank</strong></a></td>
<td title="Group Technology &amp; Operations Intern (Jan - Aug 2027)" style="word-break:break-word; overflow-wrap:anywhere;">Group Technology &amp; Operations Intern (Jan - A...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Central Region (City Area)</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://uobgroup.wd3.myworkdayjobs.com/UOBExternal/job/Central-Region-City-Area/Group-Technology---Operations-Intern--Jan---Aug-2027-_JR103169" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://papernest.wd502.myworkdayjobs.com/External_Careers_Global/job/Paris/B2C-Business-Performance-Intern_JR100095-6"><strong>Papernest</strong></a></td>
<td title="Offer Strategy and Performance Analyst Intern - B2C Operations- Paris" style="word-break:break-word; overflow-wrap:anywhere;">Offer Strategy and Performance Analyst Intern...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Paris</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://papernest.wd502.myworkdayjobs.com/External_Careers_Global/job/Paris/B2C-Business-Performance-Intern_JR100095-6" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://mmc.wd1.myworkdayjobs.com/careers/job/Melbourne---727-Collins/Graduate-Analyst--Actuarial-Consulting_R_336339-2"><strong>Marsh</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Graduate Analyst, Actuarial Consulting</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Melbourne - 727 Collins | Sydney - Barangaroo</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://mmc.wd1.myworkdayjobs.com/careers/job/Melbourne---727-Collins/Graduate-Analyst--Actuarial-Consulting_R_336339-2" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://marvell.wd1.myworkdayjobs.com/marvellcareers/job/Taipei/Hardware-Engineer-Intern_2603824"><strong>Marvell</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Hardware Engineer Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Taipei</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://marvell.wd1.myworkdayjobs.com/marvellcareers/job/Taipei/Hardware-Engineer-Intern_2603824" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://marvell.wd1.myworkdayjobs.com/marvellcareers/job/Hsinchu-City/Product-Quality-Engineer-Intern_2604438">↳ <strong>Marvell</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Product Quality Engineer Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Hsinchu City</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://marvell.wd1.myworkdayjobs.com/marvellcareers/job/Hsinchu-City/Product-Quality-Engineer-Intern_2604438" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://asml.wd3.myworkdayjobs.com/asmlext1/job/Linkou-Taiwan/Manufacturing---Reuse-Industrialization-Engineer--Mechanical----Linkou-NTF-_J-00361638"><strong>ASML</strong></a></td>
<td title="Manufacturing - Reuse Industrialization Engineer (Mechanical) - Linkou(NTF)" style="word-break:break-word; overflow-wrap:anywhere;">Manufacturing - Reuse Industrialization Engin...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Linkou<br>Taiwan</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://asml.wd3.myworkdayjobs.com/asmlext1/job/Linkou-Taiwan/Manufacturing---Reuse-Industrialization-Engineer--Mechanical----Linkou-NTF-_J-00361638" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://asml.wd3.myworkdayjobs.com/asmlext1/job/Linkou-Taiwan/Manufacturing---Reuse-Development-Engineer--Mechatronics----Linkou-NTF-_J-00361578">↳ <strong>ASML</strong></a></td>
<td title="Manufacturing - Reuse Development Engineer (Mechatronics) - Linkou(NTF)" style="word-break:break-word; overflow-wrap:anywhere;">Manufacturing - Reuse Development Engineer (M...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Linkou<br>Taiwan</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://asml.wd3.myworkdayjobs.com/asmlext1/job/Linkou-Taiwan/Manufacturing---Reuse-Development-Engineer--Mechatronics----Linkou-NTF-_J-00361578" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://parexel.wd1.myworkdayjobs.com/parexel_external_careers/job/Malaysia-Petaling-Jaya/Clinical-Data-Analyst-Intern_R0000048785"><strong>Parexel</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Clinical Data Analyst Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Malaysia-Petaling Jaya</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://parexel.wd1.myworkdayjobs.com/parexel_external_careers/job/Malaysia-Petaling-Jaya/Clinical-Data-Analyst-Intern_R0000048785" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://micron.eightfold.ai/careers/job/44081613"><strong>Micron Technology</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern - Product Development Engineer</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://micron.eightfold.ai/careers/job/44081613" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://mpc.wd1.myworkdayjobs.com/mpccareers/job/Findlay-Ohio/Associate-Business-Systems-Analyst--Intern-to-Full-Time-Conversion-_00025777"><strong>Marathon Petroleum</strong></a></td>
<td title="Associate Business Systems Analyst (Intern to Full-Time Conversion)" style="word-break:break-word; overflow-wrap:anywhere;">Associate Business Systems Analyst (Intern to...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Findlay<br>Ohio</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://mpc.wd1.myworkdayjobs.com/mpccareers/job/Findlay-Ohio/Associate-Business-Systems-Analyst--Intern-to-Full-Time-Conversion-_00025777" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://aia.wd3.myworkdayjobs.com/external/job/Hong-Kong-HK-AIA-Hong-Kong--Macau/Product-Pricing--Intern_JR-72565"><strong>AIA</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Product Pricing, Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Hong Kong<br>HK-AIA Hong Kong &amp; Macau</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://aia.wd3.myworkdayjobs.com/external/job/Hong-Kong-HK-AIA-Hong-Kong--Macau/Product-Pricing--Intern_JR-72565" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://haleon.eightfold.ai/careers/job/563705892902929"><strong>Haleon</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Operational Excellence Analyst Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Nyon<br>VD<br>Switzerland</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://haleon.eightfold.ai/careers/job/563705892902929" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://tencent.wd1.myworkdayjobs.com/tencent_careers/job/Singapore-CapitaSky/World-Model-Research-Intern_R108440"><strong>Tencent</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">World Model Research Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Singapore-CapitaSky</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://tencent.wd1.myworkdayjobs.com/tencent_careers/job/Singapore-CapitaSky/World-Model-Research-Intern_R108440" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ecolab.com/global/en/job/R00311274"><strong>Ecolab</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Dubai<br>United Arab Emirates</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ecolab.com/global/en/job/R00311274" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://uline.wd1.myworkdayjobs.com/uline_careers/job/Pleasant-Prairie-WI/Corporate-Analyst-Rotational-Program_R269971-1"><strong>Uline</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Corporate Analyst Rotational Program</td>
<td style="word-break:break-word; overflow-wrap:anywhere;"><details><summary><strong>6 locations</strong></summary>Pleasant Prairie<br>WI | Milwaukee<br>WI | Waukegan<br>IL | Glenview<br>IL | Kenosha<br>WI</details></td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://uline.wd1.myworkdayjobs.com/uline_careers/job/Pleasant-Prairie-WI/Corporate-Analyst-Rotational-Program_R269971-1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://uoh.wd103.myworkdayjobs.com/University_of_Hull_Careers/job/University-of-Hull/Research-Assistant_JR103460-1"><strong>University Of Hull</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">University of Hull</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://uoh.wd103.myworkdayjobs.com/University_of_Hull_Careers/job/University-of-Hull/Research-Assistant_JR103460-1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://iff.wd5.myworkdayjobs.com/iff_careers/job/Hilversum-Liebergerweg-Netherlands/Intern-Scent-Technology---Innovation_R24362"><strong>IFF</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern Scent Technology &amp; Innovation</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Hilversum (Liebergerweg)<br>Netherlands</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://iff.wd5.myworkdayjobs.com/iff_careers/job/Hilversum-Liebergerweg-Netherlands/Intern-Scent-Technology---Innovation_R24362" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://rgare.wd1.myworkdayjobs.com/careers/job/Malaysia-Kuala-Lumpur/Business-Analyst-Intern_J29637-1"><strong>RGA</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Business Analyst Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Malaysia<br>Kuala Lumpur</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://rgare.wd1.myworkdayjobs.com/careers/job/Malaysia-Kuala-Lumpur/Business-Analyst-Intern_J29637-1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://fa-euwp-saasfaprod1.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/mayo-us/job/398117"><strong>Mayo Clinic</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern - IT Supplier Management - Hybrid</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Rochester<br>MN<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://fa-euwp-saasfaprod1.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/mayo-us/job/398117" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://digicosolutions.bamboohr.com/careers/37"><strong>Digico Solutions</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Applied AI Engineer Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Horsh Tabet<br>Beirut<br>Lebanon</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://digicosolutions.bamboohr.com/careers/37" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://eeug.fa.us6.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX/job/20150"><strong>Diebold Nixdorf</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Technology Solutions Intern / Apprentice</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Hyderabad<br>Telangana<br>India</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://eeug.fa.us6.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX/job/20150" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://iawmqy.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/careers/job/D11245"><strong>DELL</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AI Engineering Undergraduate Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://iawmqy.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/careers/job/D11245" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://fa-euxc-saasfaprod1.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/22285" title="The Citco Group Limited"><strong>The Citco Group L...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Fullstack Python Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Dublin<br>Co. Dublin<br>Ireland</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://fa-euxc-saasfaprod1.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/22285" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_45001/job/352501">🔥 <strong>Oracle</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant - PFE 2027</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">CASABLANCA<br>Morocco</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_45001/job/352501" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://henkel.csod.com/ux/ats/careersite/1/home/requisition/91588?c=henkel"><strong>Henkel</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Local Controlling Data Science Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Makati City<br>Philippines</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://henkel.csod.com/ux/ats/careersite/1/home/requisition/91588?c=henkel" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://egmh.fa.us6.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/22505"><strong>Mas Holdings</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern - Information Technology</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Sri Lanka</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://egmh.fa.us6.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/22505" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://egmh.fa.us6.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/22520">↳ <strong>Mas Holdings</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern - Industrial Engineering</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Sri Lanka</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://egmh.fa.us6.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/22520" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://ejnh.fa.em2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/3369" title="Oxford Nanopore Technologies"><strong>Oxford Nanopore T...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Machine Learning Research Intern (3-months)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">OXFORD<br>OXFORDSHIRE<br>United Kingdom</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://ejnh.fa.em2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/3369" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://ejwl.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX/job/26163907"><strong>Marriott</strong></a></td>
<td title="University Intern - Engineering (Courtyard by Marriott Kuala Lumpur City Centre)" style="word-break:break-word; overflow-wrap:anywhere;">University Intern - Engineering (Courtyard by...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Kuala Lumpur<br>Wilayah Persekutuan Kuala Lumpur<br>Malaysia</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://ejwl.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX/job/26163907" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://ejwl.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX/job/26163909">↳ <strong>Marriott</strong></a></td>
<td title="University Intern- IT (Courtyard by Marriott Kuala Lumpur City Centre)" style="word-break:break-word; overflow-wrap:anywhere;">University Intern- IT (Courtyard by Marriott ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Kuala Lumpur<br>Wilayah Persekutuan Kuala Lumpur<br>Malaysia</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://ejwl.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX/job/26163909" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://rothcapitalpartners.applytojob.com/apply/jobs/details/NtTCdDLNTe" title="Roth Capital Partners"><strong>Roth Capital Part...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Equity Research Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Newport Beach<br>CA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://rothcapitalpartners.applytojob.com/apply/jobs/details/NtTCdDLNTe" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://cargolux-iajigs.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/cargoluxpilots/job/529" title="Cargolux Luxembourg Pilots"><strong>Cargolux Luxembou...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern Global Product Management</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Luxembourg</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://cargolux-iajigs.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/cargoluxpilots/job/529" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://iazuqy.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/12990"><strong>UCSF</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Designated Campus Building Official</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">San Francisco<br>CA<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://iazuqy.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/12990" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://fa-extu-saasfaprod1.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/4892"><strong>Akamai</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern - Software Engineering Operations</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Spain</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://fa-extu-saasfaprod1.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/4892" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://www.amazon.jobs/en/jobs/10631742/2027-software-dev-engineer-intern-cairo-egypt">🔥 <strong>Amazon</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">2027 Software Dev Engineer Intern - Cairo, Egypt</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Cairo<br>EGY</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://www.amazon.jobs/en/jobs/10631742/2027-software-dev-engineer-intern-cairo-egypt" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/aecom2/744000167537619"><strong>Aecom</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Entry-Level Civil Engineer</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Columbia<br>SC<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/aecom2/744000167537619" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/NationalSoftwareManagement1/744000167532259" title="National Software Management"><strong>National Software...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Entry Level Business Analyst</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Jersey City<br>NJ<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/NationalSoftwareManagement1/744000167532259" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996476821521"><strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Electrical Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Grand Prairie<br>TX<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996476821521" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996478384718">↳ <strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Mechanical Engineer Asc - Early Career</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Littleton<br>CO<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996478384718" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lucidmotors.com/careers/search/5290762007?gh_jid=5290762007"><strong>Lucid Motors</strong></a></td>
<td title="Intern, Associate HR Systems Functional Analyst, Summer 2027" style="word-break:break-word; overflow-wrap:anywhere;">Intern, Associate HR Systems Functional Analy...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Newark<br>CA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lucidmotors.com/careers/search/5290762007?gh_jid=5290762007" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lucidmotors.com/careers/search/5290756007?gh_jid=5290756007">↳ <strong>Lucid Motors</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern, IT Strategy Analyst, Summer 2027</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Newark<br>CA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lucidmotors.com/careers/search/5290756007?gh_jid=5290756007" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996478247774"><strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Systems Engineer (Design) - Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Moorestown<br>NJ<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996478247774" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/NationalSoftwareManagement1/744000167527529" title="National Software Management"><strong>National Software...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Entry Level Business Analyst</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Dallas<br>TX<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/NationalSoftwareManagement1/744000167527529" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996478257452"><strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Systems Engineer (Integration &amp; Test) - Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Moorestown<br>NJ<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996478257452" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996478382525">↳ <strong>Lockheed Martin</strong></a></td>
<td title="Systems Engineer (Modeling &amp; Simulation) - Intern" style="word-break:break-word; overflow-wrap:anywhere;">Systems Engineer (Modeling &amp; Simulation) - In...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Moorestown<br>NJ<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996478382525" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.lever.co/tri/4a6abfed-56c9-49ea-9e06-27b0bdddd0ab" title="Toyota Research Institute"><strong>Toyota Research I...</strong></a></td>
<td title="Robotics Intern, Interactive Robot Policy Learning" style="word-break:break-word; overflow-wrap:anywhere;">Robotics Intern, Interactive Robot Policy Lea...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Cambridge<br>MA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.lever.co/tri/4a6abfed-56c9-49ea-9e06-27b0bdddd0ab" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477893085"><strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Electrical Engineer- Early Career</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Liverpool<br>NY<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477893085" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jhu.eightfold.ai/careers/job/1133917518767" title="Johns Hopkins University"><strong>Johns Hopkins Uni...</strong></a></td>
<td title="Research Assistant (School of Medicine-Pediatrics)" style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant (School of Medicine-Pediat...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Baltimore<br>MD<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jhu.eightfold.ai/careers/job/1133917518767" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jhu.eightfold.ai/careers/job/1133917518771" title="Johns Hopkins University">↳ <strong>Johns Hopkins Uni...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant (SOM Ped Emergency Medicine)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Baltimore<br>MD<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jhu.eightfold.ai/careers/job/1133917518771" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/cowboyspace/ecdf1819-cb0d-46f3-8b96-b34c89378fa4"><strong>Cowboy Space Corp</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Tooling Design Engineer (Early Career I)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Kent<br>Washington</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/cowboyspace/ecdf1819-cb0d-46f3-8b96-b34c89378fa4" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/RedBull/744000167524309"><strong>Red Bull</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">2027 Internship, Summer - Data Analytics &amp; CRM</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Harrison<br>NJ<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/RedBull/744000167524309" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jhu.eightfold.ai/careers/job/1133917518794" title="Johns Hopkins University"><strong>Johns Hopkins Uni...</strong></a></td>
<td title="Clinical Research Assistant II (SOM Pediatric Infectious Diseases)" style="word-break:break-word; overflow-wrap:anywhere;">Clinical Research Assistant II (SOM Pediatric...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Towson<br>MD<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jhu.eightfold.ai/careers/job/1133917518794" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.allianz.com/us/en/job/110672"><strong>Allianz</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Marketing Research &amp; Strategy Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Richmond<br>Virginia<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.allianz.com/us/en/job/110672" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996478571656"><strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Software Engineer (Cyber) - Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">MD<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996478571656" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://apply.workable.com/j/BB218E9BC6"><strong>Labella Associates</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern - Landscape Architecture</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Rochester<br>NY<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://apply.workable.com/j/BB218E9BC6" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/klick1/744000167515310"><strong>Klick</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Assistant Medical Content Designer, Summer 2027</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Toronto<br>Ontario<br>CA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/klick1/744000167515310" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://barnhart-crane-rigging.breezy.hr/p/4229970744f7-intern-engineer"><strong>Barnhart</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern Engineer</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Chesapeake<br>VA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://barnhart-crane-rigging.breezy.hr/p/4229970744f7-intern-engineer" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://barnhart-crane-rigging.breezy.hr/p/537e95799ee0-intern-engineer">↳ <strong>Barnhart</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern Engineer</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Memphis<br>TN</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://barnhart-crane-rigging.breezy.hr/p/537e95799ee0-intern-engineer" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.apple.com/en-us/details/200698170/machine-learning-engineer-intern-speech-synthesis-and-audio-understanding">🔥 <strong>Apple</strong></a></td>
<td title="Machine Learning Engineer Intern - Speech Synthesis and Audio Understanding" style="word-break:break-word; overflow-wrap:anywhere;">Machine Learning Engineer Intern - Speech Syn...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Zurich</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.apple.com/en-us/details/200698170/machine-learning-engineer-intern-speech-synthesis-and-audio-understanding" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://securitycareers-aus.icims.com/jobs/1778769/security-officer-full-time-tech-campus-patrol/job?in_iframe=1"><strong>Allied Universal</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Security Officer Full Time Tech Campus Patrol</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">San Diego<br>CA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://securitycareers-aus.icims.com/jobs/1778769/security-officer-full-time-tech-campus-patrol/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477853198"><strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Component Engineer Asc - Early Career</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Littleton<br>CO<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477853198" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/quantumdiamonds/34587868-b968-44f2-be7d-e1e7af1fc2df"><strong>Quantumdiamonds</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Automation/Electrical Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Munich HQ</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/quantumdiamonds/34587868-b968-44f2-be7d-e1e7af1fc2df" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://recruiting.paylocity.com/Recruiting/Jobs/Details/4739111"><strong>Newcomb Boyd Llp</strong></a></td>
<td title="Mechanical Engineering and Electrical Engineering Co-Op" style="word-break:break-word; overflow-wrap:anywhere;">Mechanical Engineering and Electrical Enginee...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Atlanta<br>GA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://recruiting.paylocity.com/Recruiting/Jobs/Details/4739111" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/HarvardUniversity/3743990017491586"><strong>Harvard University</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Administrative Coordinator for Student Research</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Boston<br>MA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/HarvardUniversity/3743990017491586" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://bostonscientific.eightfold.ai/careers/job/563602813968810"><strong>Boston Scientific</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">R&amp;D Research Data Science Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://bostonscientific.eightfold.ai/careers/job/563602813968810" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://microsoft.eightfold.ai/careers/job/1970393557138795">🔥 <strong>Microsoft</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Software Engineering INTERN</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Barcelona<br>CT<br>Spain</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://microsoft.eightfold.ai/careers/job/1970393557138795" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/renesaselectronics/744000167507959"><strong>Renesas Electronics</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Design Verification Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Duluth<br>GEORGIA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/renesaselectronics/744000167507959" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/SAPITBusinessSysteme/744000167507524" title="Sap It Business Systeme"><strong>Sap It Business S...</strong></a></td>
<td title="SAP iXp Intern - BTP, UI &amp; Infrastructure Platforms Support" style="word-break:break-word; overflow-wrap:anywhere;">SAP iXp Intern - BTP, UI &amp; Infrastructure Pla...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Sao Leopoldo<br>RS<br>Brazil</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/SAPITBusinessSysteme/744000167507524" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://concurrent-technologies-corporation.breezy.hr/p/7c64578fe2b5-engineering-intern" title="Concurrent Technologies Corporation"><strong>Concurrent Techno...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Johnstown<br>PA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://concurrent-technologies-corporation.breezy.hr/p/7c64578fe2b5-engineering-intern" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.lever.co/esrtreit/6e1d2595-1b5d-4732-9a3d-191ab4efef31" title="Empire State Realty Trust"><strong>Empire State Real...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Design &amp; Construction Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">New York<br>New York<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.lever.co/esrtreit/6e1d2595-1b5d-4732-9a3d-191ab4efef31" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/abbvie/3743990017490836"><strong>Abbvie</strong></a></td>
<td title="2027 Biologics Analytical Research &amp; Development Intern" style="word-break:break-word; overflow-wrap:anywhere;">2027 Biologics Analytical Research &amp; Developm...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">North Chicago<br>IL<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/abbvie/3743990017490836" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://job-boards.greenhouse.io/figureai/jobs/4736969006"><strong>Figure</strong></a></td>
<td title="Embedded Software Engineering Intern [Summer 2027]" style="word-break:break-word; overflow-wrap:anywhere;">Embedded Software Engineering Intern [Summer ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">San Jose<br>CA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://job-boards.greenhouse.io/figureai/jobs/4736969006" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://ericsson.eightfold.ai/careers/job/563121776666570"><strong>Ericsson</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Services Professional Intern IT - SENA</td>
<td style="word-break:break-word; overflow-wrap:anywhere;"><details><summary><strong>4 locations</strong></summary>Cundinamarca<br>CO; Bogotá<br>Bogota<br>CO</details></td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://ericsson.eightfold.ai/careers/job/563121776666570" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/BoschGroup/744000167502279"><strong>Bosch Group</strong></a></td>
<td title="Rotational Development Program - Systems Engineer - PS" style="word-break:break-word; overflow-wrap:anywhere;">Rotational Development Program - Systems Engi...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Farmington Hills<br>MI<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/BoschGroup/744000167502279" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/rivianvw.tech/d825e285-9a30-45f3-bd33-92658d8565d3" title="Rivian And Volkswagen Group Technologies"><strong>Rivian And Volksw...</strong></a></td>
<td title="Factory Software Integration Engineering Intern (April - September 2027)" style="word-break:break-word; overflow-wrap:anywhere;">Factory Software Integration Engineering Inte...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Berlin</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/rivianvw.tech/d825e285-9a30-45f3-bd33-92658d8565d3" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/rivianvw.tech/f77dc3af-ef44-4e98-bdfe-3b93cfdd2f8c" title="Rivian And Volkswagen Group Technologies">↳ <strong>Rivian And Volksw...</strong></a></td>
<td title="Software Integration Engineering Intern (April 2027 - September 2027)" style="word-break:break-word; overflow-wrap:anywhere;">Software Integration Engineering Intern (Apri...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Berlin</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/rivianvw.tech/f77dc3af-ef44-4e98-bdfe-3b93cfdd2f8c" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/Superhuman%20Platform%20Inc/51d219e3-94fa-469e-a47a-5b5e485b9f81"><strong>Superhuman</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Machine Learning Research Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Hub - Toronto; Hub - New York</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/Superhuman%20Platform%20Inc/51d219e3-94fa-469e-a47a-5b5e485b9f81" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.lever.co/allegiantair/e3de3667-7288-46b2-b004-f4777f75f6de"><strong>Allegiant</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern, Safety and Security - Summer 2027</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Las Vegas<br>NV</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.lever.co/allegiantair/e3de3667-7288-46b2-b004-f4777f75f6de" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://job-boards.greenhouse.io/figureai/jobs/4736958006"><strong>Figure</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Test Automation Intern [Summer 2027]</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">San Jose<br>CA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://job-boards.greenhouse.io/figureai/jobs/4736958006" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/quora/cf34f80e-fe5c-454d-bc9a-4c59993ffda0"><strong>Quora</strong></a></td>
<td title="Software Engineer New Grad, Machine Learning Platform - Quora (Remote)" style="word-break:break-word; overflow-wrap:anywhere;">Software Engineer New Grad, Machine Learning ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Remote - Multiple Locations; United States; Canada</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/quora/cf34f80e-fe5c-454d-bc9a-4c59993ffda0" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477989039"><strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Systems Engineer Asc - Early Career</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Colorado Springs<br>CO<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477989039" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/fortunebrands/744000167498580"><strong>Fortune Brands</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Entry Level Operator Role for Production</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Meridian<br>ID<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/fortunebrands/744000167498580" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://job-boards.greenhouse.io/figureai/jobs/4736955006"><strong>Figure</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Developer Productivity Intern [Summer 2027]</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">San Jose<br>CA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://job-boards.greenhouse.io/figureai/jobs/4736955006" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://instacart.careers/job/?gh_jid=8488275">🔥 <strong>Instacart</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Data Science PhD Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">United States - Remote</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://instacart.careers/job/?gh_jid=8488275" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://apply.workable.com/j/60F69B047C"><strong>Ohm Advisors</strong></a></td>
<td title="Civil Engineering Intern (Hiring for May 2027) - Northern Michigan" style="word-break:break-word; overflow-wrap:anywhere;">Civil Engineering Intern (Hiring for May 2027...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;"><details><summary><strong>13 locations</strong></summary>Midland<br>MI<br>US | Hancock<br>MI<br>US | Saginaw<br>MI<br>US | Petoskey<br>MI<br>US | Kalamazoo<br>MI<br>US | Mount Pleasant<br>MI<br>States</details></td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://apply.workable.com/j/60F69B047C" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/aecom2/744000167488699"><strong>Aecom</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Engineering Intern - Environment</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Saskatoon<br>SK<br>CA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/aecom2/744000167488699" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/aecom2/744000167488232">↳ <strong>Aecom</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Engineering Intern - Environment</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Edmonton<br>AB<br>CA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/aecom2/744000167488232" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://job-boards.greenhouse.io/planetlabs/jobs/8458657"><strong>Planet</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern, Machine Learning &amp; AI</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">San Francisco<br>CA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://job-boards.greenhouse.io/planetlabs/jobs/8458657" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careersatricoh.com/gb/en/job/RE02870"><strong>Ricoh</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Data Analysis &amp; Automation Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">London<br>London<br>United Kingdom</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careersatricoh.com/gb/en/job/RE02870" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://app.mokahr.com/social-recruitment/pwc/140014#/job/3500d11a-47b7-40f3-a0c4-8a862a530cc3"><strong>PWC</strong></a></td>
<td title="Business Services and Support - Document Design and Production Services - Intern/Trainee" style="word-break:break-word; overflow-wrap:anywhere;">Business Services and Support - Document Desi...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Chengdu<br>Sichuan<br>China</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://app.mokahr.com/social-recruitment/pwc/140014#/job/3500d11a-47b7-40f3-a0c4-8a862a530cc3" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/winklevosscapital/fc79339f-9acb-4412-9cd2-b835da0260da" title="Winklevoss Capital Management"><strong>Winklevoss Capita...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Content Production Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">New York City</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/winklevosscapital/fc79339f-9acb-4412-9cd2-b835da0260da" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jhu.eightfold.ai/careers/job/1133917387280" title="Johns Hopkins University"><strong>Johns Hopkins Uni...</strong></a></td>
<td title="Research Assistant (School of Public Health-International Health)" style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant (School of Public Health-I...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Baltimore<br>MD<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jhu.eightfold.ai/careers/job/1133917387280" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://recruiting.paylocity.com/Recruiting/Jobs/Details/4738926"><strong>Deshazo Llc</strong></a></td>
<td title="Copy of Production Planning &amp; Manufacturing Intern" style="word-break:break-word; overflow-wrap:anywhere;">Copy of Production Planning &amp; Manufacturing I...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Alabaster<br>AL<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://recruiting.paylocity.com/Recruiting/Jobs/Details/4738926" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996478528996"><strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Systems Engineer Asc - Early Career</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Littleton<br>CO<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996478528996" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477179851">↳ <strong>Lockheed Martin</strong></a></td>
<td title="Field Sales Support Systems Engineer Asc - Early Career" style="word-break:break-word; overflow-wrap:anywhere;">Field Sales Support Systems Engineer Asc - Ea...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Fort Worth<br>TX<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477179851" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://microsoft.eightfold.ai/careers/job/1970393557138802">🔥 <strong>Microsoft</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Applied Scientist Intern - AI Agent Safety</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Cambridge<br>England<br>Kingdom</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://microsoft.eightfold.ai/careers/job/1970393557138802" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/sia/744000167474419"><strong>SIA</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Final year Internship - CIO, Data &amp; AI Advisory</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Paris<br>IDF<br>France</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/sia/744000167474419" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/sia/744000167473989">↳ <strong>SIA</strong></a></td>
<td title="Final Year Internship - Consultant - CIO, Data &amp; AI Advisory" style="word-break:break-word; overflow-wrap:anywhere;">Final Year Internship - Consultant - CIO, Dat...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Lyon<br>Auvergne-Rhône-Alpes<br>France</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/sia/744000167473989" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://securitycareers-aus.icims.com/jobs/1780294/security-guard-full-time-college-campus-patrol/job?in_iframe=1"><strong>Allied Universal</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Security Guard Full Time College Campus Patrol</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">New York<br>NY<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://securitycareers-aus.icims.com/jobs/1780294/security-guard-full-time-college-campus-patrol/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://securitycareers-aus.icims.com/jobs/1780255/security-officer-part-time-college-campus-patrol/job?in_iframe=1">↳ <strong>Allied Universal</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Security Officer Part Time College Campus Patrol</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Brooklyn<br>NY<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://securitycareers-aus.icims.com/jobs/1780255/security-officer-part-time-college-campus-patrol/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://securitycareers-aus.icims.com/jobs/1780254/security-guard-part-time-college-campus-patrol-driver/job?in_iframe=1">↳ <strong>Allied Universal</strong></a></td>
<td title="Security Guard Part Time College Campus Patrol Driver" style="word-break:break-word; overflow-wrap:anywhere;">Security Guard Part Time College Campus Patro...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Brooklyn<br>NY<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://securitycareers-aus.icims.com/jobs/1780254/security-guard-part-time-college-campus-patrol-driver/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://microsoft.eightfold.ai/careers/job/1970393557139312">🔥 <strong>Microsoft</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Intern - Efficient AI</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Redmond<br>WA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://microsoft.eightfold.ai/careers/job/1970393557139312" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://boards.greenhouse.io/andurilindustries/jobs/5275839007?gh_jid=5275839007"><strong>Anduril Industries</strong></a></td>
<td title="2027 Software Engineer Intern - Connected Warfare" style="word-break:break-word; overflow-wrap:anywhere;">2027 Software Engineer Intern - Connected War...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Washington<br>District of Columbia<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://boards.greenhouse.io/andurilindustries/jobs/5275839007?gh_jid=5275839007" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://climeworks.recruitee.com/o/intern-in-data-and-ai-products-80-100"><strong>Climeworks</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern in Data and AI Products (80-100%)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Zurich<br>Zürich<br>Switzerland</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://climeworks.recruitee.com/o/intern-in-data-and-ai-products-80-100" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://job-boards.greenhouse.io/vulcanelements/jobs/5507034008"><strong>Vulcan Elements</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">SCADA/HMI Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Benson<br>NC</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://job-boards.greenhouse.io/vulcanelements/jobs/5507034008" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://microsoft.eightfold.ai/careers/job/1970393557138809">🔥 <strong>Microsoft</strong></a></td>
<td title="Research Intern - AI Agents, LLM Efficiency &amp; GPU Optimization" style="word-break:break-word; overflow-wrap:anywhere;">Research Intern - AI Agents, LLM Efficiency &amp;...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Cambridge<br>England<br>Kingdom</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://microsoft.eightfold.ai/careers/job/1970393557138809" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://job-boards.greenhouse.io/vulcanelements/jobs/5503051008"><strong>Vulcan Elements</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Benson<br>NC</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://job-boards.greenhouse.io/vulcanelements/jobs/5503051008" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/coffmanengineersinc/744000167464794" title="Coffman Engineers Inc"><strong>Coffman Engineers...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Fire Protection Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Raleigh<br>NC<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/coffmanengineersinc/744000167464794" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.lever.co/vestiairecollective/cdd8e2ec-5539-45e0-9a84-91d87443ecbf"><strong>Vestiaire Collective</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Process and Tools Engineer Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Paris</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.lever.co/vestiairecollective/cdd8e2ec-5539-45e0-9a84-91d87443ecbf" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477028575"><strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Reliability Engineer Intern - N5</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Orlando<br>FL<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477028575" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477784508">↳ <strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Electrical Engineer - Early Career</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Owego<br>NY<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477784508" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://job-boards.greenhouse.io/samsungresearchamericainternship/jobs/8983715002" title="Samsung Research America Internship"><strong>Samsung Research ...</strong></a></td>
<td title="2027 Summer Intern, Speech Research (Voice Isolation)" style="word-break:break-word; overflow-wrap:anywhere;">2027 Summer Intern, Speech Research (Voice Is...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;"><details><summary><strong>4 locations</strong></summary>665 Clyde Avenue<br>Mountain View<br>CA<br>USA</details></td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://job-boards.greenhouse.io/samsungresearchamericainternship/jobs/8983715002" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://www.fanduel.careers/open-positions?gh_jid=8496320"><strong>Fanduel</strong></a></td>
<td title="Canada Research &amp; Insights Co-Op - Winter/Summer 2027" style="word-break:break-word; overflow-wrap:anywhere;">Canada Research &amp; Insights Co-Op - Winter/Sum...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Toronto Downtown Office</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://www.fanduel.careers/open-positions?gh_jid=8496320" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://recruiting.paylocity.com/Recruiting/Jobs/Details/3751675"><strong>Mezzo Technologies</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Baton Rouge<br>LA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://recruiting.paylocity.com/Recruiting/Jobs/Details/3751675" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://job-boards.greenhouse.io/vulcanelements/jobs/5500266008"><strong>Vulcan Elements</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Instructional Design Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Benson<br>NC</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://job-boards.greenhouse.io/vulcanelements/jobs/5500266008" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/BSInternational/744000167459075"><strong>B S International</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Creative Design Internship</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Dordrecht<br>ZH<br>NL</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/BSInternational/744000167459075" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://job-boards.greenhouse.io/terrapowerllc/jobs/4557005009"><strong>Terrapower Llc</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AI Developer Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Bellevue<br>WA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://job-boards.greenhouse.io/terrapowerllc/jobs/4557005009" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://job-boards.greenhouse.io/vulcanelements/jobs/5510782008"><strong>Vulcan Elements</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Materials Analysis Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Triangle Park<br>NC</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://job-boards.greenhouse.io/vulcanelements/jobs/5510782008" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://job-boards.greenhouse.io/nationallifeinsurancecompany/jobs/4556489009" title="National Life Insurance Company"><strong>National Life Ins...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Actuarial Systems Intern - Summer 2027</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Addison<br>TX; Montpelier<br>VT</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://job-boards.greenhouse.io/nationallifeinsurancecompany/jobs/4556489009" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996478012766"><strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Data Analyst Asc - Early Career</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Fort Worth<br>TX<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996478012766" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477990513">↳ <strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Data Scientist Asc - Early Career</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Fort Worth<br>TX<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477990513" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.actalentservices.com/us/en/job/JP-006482790"><strong>Actalent</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Clinical Research Assistant (Medical Assistant)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Chicago<br>Illinois<br>USA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.actalentservices.com/us/en/job/JP-006482790" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://www.netradyne.com/company/careers?gh_jid=4763270005"><strong>Netradyne</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AI Research &amp; Engineering Intern-1</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">San Diego<br>California<br>United States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://www.netradyne.com/company/careers?gh_jid=4763270005" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/winklevosscapital/7f79d424-610f-4948-8582-f4fc353a5b58" title="Winklevoss Capital Management"><strong>Winklevoss Capita...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Software Engineering Intern (Winter 2027)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">New York City</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/winklevosscapital/7f79d424-610f-4948-8582-f4fc353a5b58" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/aecom2/744000167449799"><strong>Aecom</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Traffic Engineer Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Birmingham<br>AL<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/aecom2/744000167449799" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers-gdms.icims.com/jobs/91272/cybersecurity-intern-engineer/job?in_iframe=1" title="General Dynamics Mission Systems Inc"><strong>General Dynamics ...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Cybersecurity Intern Engineer</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Huntsville<br>AL<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers-gdms.icims.com/jobs/91272/cybersecurity-intern-engineer/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/aecom2/744000167447249"><strong>Aecom</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Water Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Calgary<br>AB<br>CA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/aecom2/744000167447249" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996476897449"><strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Systems Engineer Asc - Early Career</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Marietta<br>GA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996476897449" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477786051">↳ <strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Items Analyst Asc - Early Career</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Marietta<br>GA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477786051" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477968175">↳ <strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Items Analyst Asc - Early Career</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Fort Worth<br>TX<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477968175" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.actalentservices.com/us/en/job/JP-006482639"><strong>Actalent</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Entry Level Mechanical Engineer</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Broomfield<br>Colorado<br>USA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.actalentservices.com/us/en/job/JP-006482639" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://job-boards.greenhouse.io/samsungresearchamericainternship/jobs/8983802002" title="Samsung Research America Internship"><strong>Samsung Research ...</strong></a></td>
<td title="2027 Summer Intern, Speech Research (ASR Interpretability)" style="word-break:break-word; overflow-wrap:anywhere;">2027 Summer Intern, Speech Research (ASR Inte...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;"><details><summary><strong>4 locations</strong></summary>665 Clyde Avenue<br>Mountain View<br>CA<br>USA</details></td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://job-boards.greenhouse.io/samsungresearchamericainternship/jobs/8983802002" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://www.asm.com/open-vacancies/?gh_jid=5082186101"><strong>ASM</strong></a></td>
<td title="ASM Global Early Careers | Engineering &amp; Technology" style="word-break:break-word; overflow-wrap:anywhere;">ASM Global Early Careers | Engineering &amp; Tech...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">China &gt; Shanghai</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://www.asm.com/open-vacancies/?gh_jid=5082186101" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://boards.greenhouse.io/andurilindustries/jobs/5296461007?gh_jid=5296461007"><strong>Anduril Industries</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">2027 Product Sourcing Engineer Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;"><details><summary><strong>5 locations</strong></summary>Bellevue<br>Washington<br>United States; Costa Mesa<br>California<br>United States</details></td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://boards.greenhouse.io/andurilindustries/jobs/5296461007?gh_jid=5296461007" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://www.asm.com/open-vacancies/?gh_jid=5082185101"><strong>ASM</strong></a></td>
<td title="ASM Global Early Careers | Engineering &amp; Technology" style="word-break:break-word; overflow-wrap:anywhere;">ASM Global Early Careers | Engineering &amp; Tech...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://www.asm.com/open-vacancies/?gh_jid=5082185101" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://boards.greenhouse.io/andurilindustries/jobs/5277788007?gh_jid=5277788007"><strong>Anduril Industries</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">2027 New Grad Product Manager</td>
<td style="word-break:break-word; overflow-wrap:anywhere;"><details><summary><strong>5 locations</strong></summary>Costa Mesa<br>California<br>United States; Washington<br>District of Columbia<br>United States</details></td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://boards.greenhouse.io/andurilindustries/jobs/5277788007?gh_jid=5277788007" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://www.asm.com/open-vacancies/?gh_jid=5082184101"><strong>ASM</strong></a></td>
<td title="ASM Global Early Careers | Engineering &amp; Technology" style="word-break:break-word; overflow-wrap:anywhere;">ASM Global Early Careers | Engineering &amp; Tech...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Netherlands &gt; Almere</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://www.asm.com/open-vacancies/?gh_jid=5082184101" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://recruiting.paylocity.com/Recruiting/Jobs/Details/4579327" title="Joffe Emergency Services"><strong>Joffe Emergency S...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Campus Security Officer | Full-Time</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">San Francisco<br>CA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://recruiting.paylocity.com/Recruiting/Jobs/Details/4579327" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://www.asm.com/open-vacancies/?gh_jid=5082183101"><strong>ASM</strong></a></td>
<td title="ASM Global Early Careers | Engineering &amp; Technology" style="word-break:break-word; overflow-wrap:anywhere;">ASM Global Early Careers | Engineering &amp; Tech...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">US &gt; Arizona &gt; Phoenix</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://www.asm.com/open-vacancies/?gh_jid=5082183101" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/aecom2/744000167430590"><strong>Aecom</strong></a></td>
<td title="Part-Time, Entry Level Assistant Design Project Manager" style="word-break:break-word; overflow-wrap:anywhere;">Part-Time, Entry Level Assistant Design Proje...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">New York<br>NY<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/aecom2/744000167430590" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477457015"><strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Systems Engineer Asc - Early Career</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Fort Worth<br>TX<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477457015" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/scoreplay/81ef88d4-1b0d-43bd-960e-01a9dbfa7834"><strong>Scoreplay</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Forward Deployed Engineer - Intern (Paris)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Paris office</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/scoreplay/81ef88d4-1b0d-43bd-960e-01a9dbfa7834" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996476844328"><strong>Lockheed Martin</strong></a></td>
<td title="Field Sales Support Systems Engineer Asc - Early Career" style="word-break:break-word; overflow-wrap:anywhere;">Field Sales Support Systems Engineer Asc - Ea...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Marietta<br>GA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996476844328" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://apply.workable.com/j/E7A84882CE" title="International Institute Of Tropical Agriculture Iita"><strong>International Ins...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant II(Field Technician)-ATHAZ</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Lusaka<br>Lusaka Province<br>ZM</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://apply.workable.com/j/E7A84882CE" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://apply-hourly-internationalmotors.icims.com/jobs/62588/entry-level-product-engineer%2c-product-compliance/job?hub=9&amp;in_iframe=1" title="International Motors Llc"><strong>International Mot...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Entry-Level Product Engineer, Product Compliance</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Lisle<br>IL<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://apply-hourly-internationalmotors.icims.com/jobs/62588/entry-level-product-engineer%2c-product-compliance/job?hub=9&amp;in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://apply-hourly-internationalmotors.icims.com/jobs/62578/entry-level-platform-engineer/job?hub=9&amp;in_iframe=1" title="International Motors Llc">↳ <strong>International Mot...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Entry-Level Platform Engineer</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Lisle<br>IL<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://apply-hourly-internationalmotors.icims.com/jobs/62578/entry-level-platform-engineer/job?hub=9&amp;in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers-gdms.icims.com/jobs/90646/production-%26-installation-support-intern-engineer/job?in_iframe=1" title="General Dynamics Mission Systems Inc"><strong>General Dynamics ...</strong></a></td>
<td title="Production &amp; Installation Support Intern Engineer" style="word-break:break-word; overflow-wrap:anywhere;">Production &amp; Installation Support Intern Engi...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Pittsfield<br>MA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers-gdms.icims.com/jobs/90646/production-%26-installation-support-intern-engineer/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://apply-hourly-internationalmotors.icims.com/jobs/62575/entry-level-human-factors-and-ergonomics-engineer/job?hub=9&amp;in_iframe=1" title="International Motors Llc"><strong>International Mot...</strong></a></td>
<td title="Entry-Level Human Factors and Ergonomics Engineer" style="word-break:break-word; overflow-wrap:anywhere;">Entry-Level Human Factors and Ergonomics Engi...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Lisle<br>IL<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://apply-hourly-internationalmotors.icims.com/jobs/62575/entry-level-human-factors-and-ergonomics-engineer/job?hub=9&amp;in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://www.ycombinator.com/companies/hud/jobs/CKb9GL5-gtm-engineer-intern-summer-2027"><strong>HUD</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">GTM Engineer Intern (Summer 2027)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">San Francisco / Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://www.ycombinator.com/companies/hud/jobs/CKb9GL5-gtm-engineer-intern-summer-2027" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://www.ycombinator.com/companies/hud/jobs/6e6BGmt-research-engineer-intern-summer-2027">↳ <strong>HUD</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Engineer Intern (Summer 2027)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">San Francisco</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://www.ycombinator.com/companies/hud/jobs/6e6BGmt-research-engineer-intern-summer-2027" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.lever.co/emma-sleep/145ad32c-e0b1-4ef9-8c11-b7175ab26400" title="Emma The Sleep Company"><strong>Emma The Sleep Co...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Production Process Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Lisbon</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.lever.co/emma-sleep/145ad32c-e0b1-4ef9-8c11-b7175ab26400" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://job-boards.greenhouse.io/quantumspacellc/jobs/4551277009"><strong>Quantum Space</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Mechanical Engineering Intern (Spring 2027)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Tulsa<br>OK</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://job-boards.greenhouse.io/quantumspacellc/jobs/4551277009" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://securitycareers-aus.icims.com/jobs/1780040/security-officer-part-time-unarmed-campus-patrol/job?in_iframe=1"><strong>Allied Universal</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Security Officer Part Time Unarmed Campus Patrol</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Shreveport<br>LA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://securitycareers-aus.icims.com/jobs/1780040/security-officer-part-time-unarmed-campus-patrol/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://luminorbank.teamtailor.com/jobs/8893395-it-onsite-support-intern-lt"><strong>Luminor Group</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">IT Onsite Support Intern LT</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Vilnius<br>Lithuania</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://luminorbank.teamtailor.com/jobs/8893395-it-onsite-support-intern-lt" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers-peraton.icims.com/jobs/170088/summer-2027-business-information-technology-intern/job?in_iframe=1"><strong>Peraton</strong></a></td>
<td title="Summer 2027 Business Information Technology Intern" style="word-break:break-word; overflow-wrap:anywhere;">Summer 2027 Business Information Technology I...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Reston<br>VA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers-peraton.icims.com/jobs/170088/summer-2027-business-information-technology-intern/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://securitycareers-aus.icims.com/jobs/1779707/security-officer---unarmed---data-campus/job?in_iframe=1"><strong>Allied Universal</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Security Officer - Unarmed - Data Campus</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Sparks<br>NV<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://securitycareers-aus.icims.com/jobs/1779707/security-officer---unarmed---data-campus/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers-gd-ots.icims.com/jobs/38954/intern%2c-technical-support-%28tool-%26-design%29/job?in_iframe=1" title="General Dynamics Ordnance Tactical Systems"><strong>General Dynamics ...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern, Technical Support (Tool &amp; Design)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Lincoln<br>NE<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers-gd-ots.icims.com/jobs/38954/intern%2c-technical-support-%28tool-%26-design%29/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://recruiting.paylocity.com/Recruiting/Jobs/Details/4238289"><strong>Rdr Inc</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Entry Level Security Administrative Specialist</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Denver<br>CO<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://recruiting.paylocity.com/Recruiting/Jobs/Details/4238289" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.dayforcehcm.com/en-US/sgi/CANDIDATEPORTAL/jobs/1756"><strong>Swanson Group Inc</strong></a></td>
<td title="Entry Level Production Associate (Part Time) - Days - Glendale, OR" style="word-break:break-word; overflow-wrap:anywhere;">Entry Level Production Associate (Part Time) ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Glendale<br>OR<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.dayforcehcm.com/en-US/sgi/CANDIDATEPORTAL/jobs/1756" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.dayforcehcm.com/en-US/sgi/CANDIDATEPORTAL/jobs/1751">↳ <strong>Swanson Group Inc</strong></a></td>
<td title="Entry Level Production Associate (Part Time) - Graveyard - Glendale, OR Dry Veneer" style="word-break:break-word; overflow-wrap:anywhere;">Entry Level Production Associate (Part Time) ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Glendale<br>OR<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.dayforcehcm.com/en-US/sgi/CANDIDATEPORTAL/jobs/1751" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.dayforcehcm.com/en-US/sgi/CANDIDATEPORTAL/jobs/1746">↳ <strong>Swanson Group Inc</strong></a></td>
<td title="Entry level Production Associate (Part Time) - Swing - Glendale, OR" style="word-break:break-word; overflow-wrap:anywhere;">Entry level Production Associate (Part Time) ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Glendale<br>OR<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.dayforcehcm.com/en-US/sgi/CANDIDATEPORTAL/jobs/1746" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://apply.workable.com/j/FEB6093D53"><strong>N Mi</strong></a></td>
<td title="Full-stack Data Intern - 6-month end-of-studies internship" style="word-break:break-word; overflow-wrap:anywhere;">Full-stack Data Intern - 6-month end-of-studi...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Paris<br>Île-de-France<br>France</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://apply.workable.com/j/FEB6093D53" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://job-boards.greenhouse.io/themaritimeaquarium/jobs/5509249008"><strong>Maritime Aquarium</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Undergraduate Research Intern (Seasonal)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Norwalk<br>Connecticut</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://job-boards.greenhouse.io/themaritimeaquarium/jobs/5509249008" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.msccruises.com/gb/en/job/16951"><strong>Msc Cruises</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Junior Architect Port Development Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Geneva<br>Switzerland</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.msccruises.com/gb/en/job/16951" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/Meritis/744000167398312"><strong>Meritis</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Business Developer Grands Comptes (H/F)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Paris<br>IDF<br>France</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/Meritis/744000167398312" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/quantumdiamonds/aa3432c3-e1e3-4b30-a5b2-e52e74fc20f1"><strong>Quantumdiamonds</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Hardware Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Munich HQ</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/quantumdiamonds/aa3432c3-e1e3-4b30-a5b2-e52e74fc20f1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://marex.breezy.hr/p/2a8ba6b564e001-financial-products-sales-support-intern"><strong>Marex</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Financial Products Sales Support Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Milan<br>Italy</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://marex.breezy.hr/p/2a8ba6b564e001-financial-products-sales-support-intern" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://ats.rippling.com/tesolife-us-inc/jobs/e7485e69-93d2-4c81-9fb6-1465754557eb"><strong>Tesolife Us Inc</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Spring Graphic Design Intern (Unpaid)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Flushing<br>NY</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://ats.rippling.com/tesolife-us-inc/jobs/e7485e69-93d2-4c81-9fb6-1465754557eb" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://securitycareers-aus.icims.com/jobs/1780150/security-officer-part-time-campus-patrol/job?in_iframe=1"><strong>Allied Universal</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Security Officer Part Time Campus Patrol</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Wilmington<br>NC<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://securitycareers-aus.icims.com/jobs/1780150/security-officer-part-time-campus-patrol/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://join.pmicareers.com/gb/en/job/36918" title="Philip Morris International"><strong>Philip Morris Int...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Lab Analyst Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Bologna<br>Italy</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://join.pmicareers.com/gb/en/job/36918" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/brainlab/744000167380620"><strong>Brainlab</strong></a></td>
<td title="Working Student Regulatory Affairs - Product Registrations" style="word-break:break-word; overflow-wrap:anywhere;">Working Student Regulatory Affairs - Product ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Munich<br>BY<br>DE</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/brainlab/744000167380620" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://securitycareers-aus.icims.com/jobs/1780281/security-officer-armed-experienced-campus/job?in_iframe=1"><strong>Allied Universal</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Security Officer Armed Experienced Campus</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">West Palm Beach<br>FL<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://securitycareers-aus.icims.com/jobs/1780281/security-officer-armed-experienced-campus/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.apptweak.com/o/business-analyst-intern-3"><strong>Apptweak</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Business Analyst Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Brussels<br>Brussels<br>Belgium</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.apptweak.com/o/business-analyst-intern-3" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://securitycareers-aus.icims.com/jobs/1780261/security-officer---armed-corporate-campus/job?in_iframe=1"><strong>Allied Universal</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Security Officer - Armed Corporate Campus</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Kalamazoo<br>MI<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://securitycareers-aus.icims.com/jobs/1780261/security-officer---armed-corporate-campus/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://recruiting.paylocity.com/Recruiting/Jobs/Details/4638386" title="Omaha Performing Arts Society"><strong>Omaha Performing ...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Campus Security Guard - Part Time</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Omaha<br>NE<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://recruiting.paylocity.com/Recruiting/Jobs/Details/4638386" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://dsm.eightfold.ai/careers/job/562949979102648"><strong>Dsm Firmenich</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Technical marketing intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Shanghai<br>China</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://dsm.eightfold.ai/careers/job/562949979102648" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/sanovio/65238ab9-20a4-4942-bafa-137068782138"><strong>Sanovio Gmbh</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Software Engineering Intern (Full-Stack)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Munich</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/sanovio/65238ab9-20a4-4942-bafa-137068782138" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/sanovio/47a1c3a9-3329-48f9-9199-be9f164eded3">↳ <strong>Sanovio Gmbh</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AI Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Munich</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/sanovio/47a1c3a9-3329-48f9-9199-be9f164eded3" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.lever.co/woven-by-toyota/e91bbef9-676b-4f4b-ab1a-0b08066eab51"><strong>Woven By Toyota</strong></a></td>
<td title="Research Engineer, Applied Robot Learning (Internship)" style="word-break:break-word; overflow-wrap:anywhere;">Research Engineer, Applied Robot Learning (In...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Tokyo</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.lever.co/woven-by-toyota/e91bbef9-676b-4f4b-ab1a-0b08066eab51" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://microsoft.eightfold.ai/careers/job/1970393557079316">🔥 <strong>Microsoft</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Data Center Technicians INTERN</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Hebei<br>China</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://microsoft.eightfold.ai/careers/job/1970393557079316" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.lever.co/woven-by-toyota/5ecb5df1-95b2-41c6-9743-d7dc3b82bad8"><strong>Woven By Toyota</strong></a></td>
<td title="Software Engineer, Applied Robot Learning (Internship)" style="word-break:break-word; overflow-wrap:anywhere;">Software Engineer, Applied Robot Learning (In...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Tokyo</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.lever.co/woven-by-toyota/5ecb5df1-95b2-41c6-9743-d7dc3b82bad8" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://infineon.eightfold.ai/careers/job/563808972501263" title="Infineon Technologies"><strong>Infineon Technolo...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Technical Translator Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Shanghai<br>Shanghai<br>China</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://infineon.eightfold.ai/careers/job/563808972501263" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.dayforcehcm.com/en-US/bekco/CANDIDATEPORTAL/jobs/39695"><strong>Ben E Keith Company</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">ASPIRE Corporate IT Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Fort Worth<br>TX<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.dayforcehcm.com/en-US/bekco/CANDIDATEPORTAL/jobs/39695" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.dayforcehcm.com/en-US/zahgroup/CANDIDATEPORTAL/jobs/13506"><strong>Klein Tools</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Product Management Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Lincolnshire<br>IL<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.dayforcehcm.com/en-US/zahgroup/CANDIDATEPORTAL/jobs/13506" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://ats.rippling.com/tcm/jobs/2a2ef2bc-f7cd-480e-beae-5fd869b3f470"><strong>TCM</strong></a></td>
<td title="QA/QC Representative, Campus Planning &amp; Facilities" style="word-break:break-word; overflow-wrap:anywhere;">QA/QC Representative, Campus Planning &amp; Facil...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Prairie View<br>TX</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://ats.rippling.com/tcm/jobs/2a2ef2bc-f7cd-480e-beae-5fd869b3f470" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">1d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/westerndigital/744000167364669"><strong>Western Digital</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern, Firmware Engineering</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Petaling Jaya<br>Selangor<br>Malaysia</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/westerndigital/744000167364669" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/BoschGroup/744000167364609"><strong>Bosch Group</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Sales Data Analyst Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">South Jakarta<br>DKI Jakarta<br>ID</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/BoschGroup/744000167364609" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.dayforcehcm.com/en-US/medplast/CANDIDATEPORTAL/jobs/32341"><strong>Viant Medical</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">San Antonio<br>TX<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.dayforcehcm.com/en-US/medplast/CANDIDATEPORTAL/jobs/32341" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477413298"><strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Software Engineer - Early Career</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Huntsville<br>AL<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477413298" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477783255">↳ <strong>Lockheed Martin</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Software Engineer Intern - Summer 2027</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Huntsville<br>AL<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lockheedmartin.eightfold.ai/careers/job/996477783255" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers-scsengineers.icims.com/jobs/5605/civil-or-environmental-engineering-intern/job?in_iframe=1"><strong>Scs Engineers</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Civil or Environmental Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Omaha<br>NE<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers-scsengineers.icims.com/jobs/5605/civil-or-environmental-engineering-intern/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers-dartmouth-hitchcock.icims.com/jobs/47485/research-assistant---data-coordinator/job?in_iframe=1" title="Dartmouth Hitchcock Health"><strong>Dartmouth Hitchco...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant - Data Coordinator</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Lebanon<br>NH<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers-dartmouth-hitchcock.icims.com/jobs/47485/research-assistant---data-coordinator/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers-dewberry.icims.com/jobs/19771/entry-level-transportation-engineer/job?in_iframe=1"><strong>Dewberry</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Entry Level Transportation Engineer</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Charlotte<br>NC<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers-dewberry.icims.com/jobs/19771/entry-level-transportation-engineer/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers-dewberry.icims.com/jobs/19738/civil-engineering-intern/job?in_iframe=1">↳ <strong>Dewberry</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Civil Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Virginia Beach<br>VA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers-dewberry.icims.com/jobs/19738/civil-engineering-intern/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.dayforcehcm.com/en-US/standex/CANDIDATEPORTAL/jobs/4732"><strong>Standex</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Engineering - Co-Operative</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Fairfield<br>OH<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.dayforcehcm.com/en-US/standex/CANDIDATEPORTAL/jobs/4732" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers-gdeb.icims.com/jobs/30884/entry-level-component-engineer/job?in_iframe=1" title="General Dynamics Electric Boat"><strong>General Dynamics ...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Entry Level Component Engineer</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">New London<br>CT<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers-gdeb.icims.com/jobs/30884/entry-level-component-engineer/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://uscareers-lewisenergy.icims.com/jobs/12593/it-intern/job?in_iframe=1" title="Lewis Resource Management Llc"><strong>Lewis Resource Ma...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">IT Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">San Antonio<br>TX<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://uscareers-lewisenergy.icims.com/jobs/12593/it-intern/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.dayforcehcm.com/en-US/kiddeglobal/CANDIDATEPORTAL/jobs/5861" title="Kidde Global Solutions"><strong>Kidde Global Solu...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Mechanical Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Bradenton<br>FL<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.dayforcehcm.com/en-US/kiddeglobal/CANDIDATEPORTAL/jobs/5861" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/hud/5e86e5e2-6b0a-41fd-b186-631b267a9cb6"><strong>HUD</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Engineer Intern (Summer 2027)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">San Francisco; Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/hud/5e86e5e2-6b0a-41fd-b186-631b267a9cb6" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/hud/85307abc-060e-4dd1-9b49-d5e018da2b70">↳ <strong>HUD</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">GTM Engineer Intern (Summer 2027)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">San Francisco; Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/hud/85307abc-060e-4dd1-9b49-d5e018da2b70" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/atp/9d0929eb-6944-4cbb-8d6e-db3ff6009c03" title="At Process Technologies"><strong>At Process Techno...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Electrical Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Waltham<br>MA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/atp/9d0929eb-6944-4cbb-8d6e-db3ff6009c03" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/atp/7466022a-d5e4-4174-970c-d0b72f49389c" title="At Process Technologies">↳ <strong>At Process Techno...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Project Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Waltham<br>MA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/atp/7466022a-d5e4-4174-970c-d0b72f49389c" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/atp/1278a1c5-a2f7-45c7-b60c-d51a4fa8c7f8" title="At Process Technologies">↳ <strong>At Process Techno...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Test &amp; Reliability Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Waltham<br>MA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/atp/1278a1c5-a2f7-45c7-b60c-d51a4fa8c7f8" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/atp/8281d6fa-b4f9-4f43-82b3-0fc551571a04" title="At Process Technologies">↳ <strong>At Process Techno...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Automation &amp; Controls Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Waltham<br>MA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/atp/8281d6fa-b4f9-4f43-82b3-0fc551571a04" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://job-boards.greenhouse.io/trustbank/jobs/8236748003"><strong>Trust Bank</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Design Creative Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://job-boards.greenhouse.io/trustbank/jobs/8236748003" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/abbvie/3743990017473736"><strong>Abbvie</strong></a></td>
<td title="2027 Bioinformatics Intern - Spatial Transcriptomics &amp; LLM-based Spatial-Analysis (PhD)" style="word-break:break-word; overflow-wrap:anywhere;">2027 Bioinformatics Intern - Spatial Transcri...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">South San Francisco<br>CA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/abbvie/3743990017473736" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.lever.co/woven-by-toyota/1bf44129-f171-4896-ae20-5a1d6e688aaf"><strong>Woven By Toyota</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Machine Learning Platform Engineer (Internship)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Tokyo</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.lever.co/woven-by-toyota/1bf44129-f171-4896-ae20-5a1d6e688aaf" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://job-boards.greenhouse.io/trustbank/jobs/8236744003"><strong>Trust Bank</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Technology Intern (Mobile Engineering)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://job-boards.greenhouse.io/trustbank/jobs/8236744003" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://job-boards.greenhouse.io/trustbank/jobs/8236742003">↳ <strong>Trust Bank</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Technology Intern (Backend Engineering)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://job-boards.greenhouse.io/trustbank/jobs/8236742003" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://apply.workable.com/j/2DC7035FBB"><strong>Control Risks</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern- Operational Security</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Bogotá<br>Bogota<br>CO</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://apply.workable.com/j/2DC7035FBB" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.smartrecruiters.com/intuitive/744000167342199"><strong>Intuitive</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Manufacturing Software Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Sunnyvale<br>CA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.smartrecruiters.com/intuitive/744000167342199" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/cobot/4ebb8088-8efe-4944-b8fd-08747ef7db27"><strong>Cobot</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AI Research Engineer Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Santa Clara</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/cobot/4ebb8088-8efe-4944-b8fd-08747ef7db27" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/cobot/413b33ca-8093-484e-9fc7-a434ed1e2686">↳ <strong>Cobot</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">SWE Intern, Agentic Robotics - Rising Senior</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Santa Clara</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/cobot/413b33ca-8093-484e-9fc7-a434ed1e2686" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/cobot/bd756ea5-7cd6-4c43-b9ea-2fc3bce3cca0">↳ <strong>Cobot</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">SWE Intern, Autonomy - Rising Senior</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Santa Clara</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/cobot/bd756ea5-7cd6-4c43-b9ea-2fc3bce3cca0" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/cobot/bd9e3402-4d7f-48ad-8ce8-febb81364b56">↳ <strong>Cobot</strong></a></td>
<td title="SWE Intern, Autonomy - Rising Freshmen, Sophomores &amp; Juniors" style="word-break:break-word; overflow-wrap:anywhere;">SWE Intern, Autonomy - Rising Freshmen, Sopho...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Santa Clara</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/cobot/bd9e3402-4d7f-48ad-8ce8-febb81364b56" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/cobot/dccda7eb-ecb0-4b68-ad18-cc974c6904a5">↳ <strong>Cobot</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">SWE Intern, Agentic Robotics - Graduate Level</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Santa Clara</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/cobot/dccda7eb-ecb0-4b68-ad18-cc974c6904a5" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/cobot/588be72a-87f1-4c61-80df-19d8656113f7">↳ <strong>Cobot</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Test Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Santa Clara</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/cobot/588be72a-87f1-4c61-80df-19d8656113f7" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ashbyhq.com/cobot/55e5c261-148e-4447-b1e9-b0cdb4f3df9a">↳ <strong>Cobot</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Mechanical Engineer Intern, Design &amp; Validation</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Santa Clara</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ashbyhq.com/cobot/55e5c261-148e-4447-b1e9-b0cdb4f3df9a" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://externalcareers-ohsu.icims.com/jobs/45112/ti-clinical-research-assistant/job?in_iframe=1" title="Oregon Health Science University"><strong>Oregon Health Sci...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">TI Clinical Research Assistant</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Portland<br>OR<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://externalcareers-ohsu.icims.com/jobs/45112/ti-clinical-research-assistant/job?in_iframe=1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.viega.com/eu/en/job/18039"><strong>Viega</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Engineering Services Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Remote (city) USA<br>Remote USA<br>USA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.viega.com/eu/en/job/18039" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://marmon.wd501.myworkdayjobs.com/Marmon_Internships/job/Chicago-IL/Fleet-Engineering-Intern_JR0000047571"><strong>Marmon</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Fleet Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Chicago<br>IL</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://marmon.wd501.myworkdayjobs.com/Marmon_Internships/job/Chicago-IL/Fleet-Engineering-Intern_JR0000047571" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://intel.wd1.myworkdayjobs.com/external/job/US-Oregon-Hillsboro/AI-LLM-Engineering-PhD-Intern_JR0290233">🔥 <strong>Intel</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AI/LLM Engineering PhD Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">US<br>Oregon<br>Hillsboro</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://intel.wd1.myworkdayjobs.com/external/job/US-Oregon-Hillsboro/AI-LLM-Engineering-PhD-Intern_JR0290233" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://tmobile.wd1.myworkdayjobs.com/external/job/Overland-Park-Kansas/Summer-2027-AI-Engineering-Intern_REQ385419"><strong>T Mobile</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Summer 2027 AI Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Overland Park<br>Kansas</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://tmobile.wd1.myworkdayjobs.com/external/job/Overland-Park-Kansas/Summer-2027-AI-Engineering-Intern_REQ385419" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://gevernova.wd5.myworkdayjobs.com/vernova_externalsite/job/Chennai/Intern_R5061434-2"><strong>Ge Vernova</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Software Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Chennai</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://gevernova.wd5.myworkdayjobs.com/vernova_externalsite/job/Chennai/Intern_R5061434-2" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://gevernova.wd5.myworkdayjobs.com/vernova_externalsite/job/Richmond-USA/GE-Vernova-Steam-Service-Engineering-Co-op---Spring-2027_R5061867">↳ <strong>Ge Vernova</strong></a></td>
<td title="GE Vernova Steam Service Engineering Co-op - Spring 2027" style="word-break:break-word; overflow-wrap:anywhere;">GE Vernova Steam Service Engineering Co-op - ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Richmond USA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://gevernova.wd5.myworkdayjobs.com/vernova_externalsite/job/Richmond-USA/GE-Vernova-Steam-Service-Engineering-Co-op---Spring-2027_R5061867" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://gevernova.wd5.myworkdayjobs.com/vernova_externalsite/job/Clearwater/GE-Vernova-Manufacturing-Engineer-Intern---Summer-2027_R5059246-2">↳ <strong>Ge Vernova</strong></a></td>
<td title="GE Vernova Manufacturing Engineer Intern - Summer 2027" style="word-break:break-word; overflow-wrap:anywhere;">GE Vernova Manufacturing Engineer Intern - Su...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Clearwater</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://gevernova.wd5.myworkdayjobs.com/vernova_externalsite/job/Clearwater/GE-Vernova-Manufacturing-Engineer-Intern---Summer-2027_R5059246-2" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://ag.wd3.myworkdayjobs.com/airbus/job/Albacete/XMLNAME--DIGITALCAMPUS-Technical-Leader---SAP-BI---BW---M-F-_JR10427492-1"><strong>Airbus</strong></a></td>
<td title="#DIGITAL CAMPUS Technical Leader - SAP BI / BW (M/F)" style="word-break:break-word; overflow-wrap:anywhere;">#DIGITAL CAMPUS Technical Leader - SAP BI / B...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Albacete</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://ag.wd3.myworkdayjobs.com/airbus/job/Albacete/XMLNAME--DIGITALCAMPUS-Technical-Leader---SAP-BI---BW---M-F-_JR10427492-1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nvidia.wd5.myworkdayjobs.com/nvidiaexternalcareersite/job/Vietnam-Hanoi/AI-Acceleration-and-Optimization-Intern---2027_JR2031426">🔥 <strong>Nvidia</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AI Acceleration and Optimization Intern - 2027</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Vietnam<br>Hanoi | Vietnam<br>Ho Chi Minh City</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nvidia.wd5.myworkdayjobs.com/nvidiaexternalcareersite/job/Vietnam-Hanoi/AI-Acceleration-and-Optimization-Intern---2027_JR2031426" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nvidia.wd5.myworkdayjobs.com/nvidiaexternalcareersite/job/Vietnam-Hanoi/Software-Engineering-Intern--Cosmos-Engineering---2027_JR2031549">↳ 🔥 <strong>Nvidia</strong></a></td>
<td title="Software Engineering Intern, Cosmos Engineering - 2027" style="word-break:break-word; overflow-wrap:anywhere;">Software Engineering Intern, Cosmos Engineeri...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Vietnam<br>Hanoi | Vietnam<br>Ho Chi Minh City</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nvidia.wd5.myworkdayjobs.com/nvidiaexternalcareersite/job/Vietnam-Hanoi/Software-Engineering-Intern--Cosmos-Engineering---2027_JR2031549" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nvidia.wd5.myworkdayjobs.com/nvidiaexternalcareersite/job/Taiwan-Taipei/Mixed-Signal-Design-Engineer--RDSS-Intern-_JR2031204">↳ 🔥 <strong>Nvidia</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Mixed Signal Design Engineer (RDSS Intern)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Taiwan<br>Taipei | Taiwan<br>Hsinchu</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nvidia.wd5.myworkdayjobs.com/nvidiaexternalcareersite/job/Taiwan-Taipei/Mixed-Signal-Design-Engineer--RDSS-Intern-_JR2031204" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nvidia.wd5.myworkdayjobs.com/nvidiaexternalcareersite/job/China-Shanghai/Applied-Deep-Learning-Algorithm-Intern---Autonomous-Driving--2027_JR2030779-1">↳ 🔥 <strong>Nvidia</strong></a></td>
<td title="Applied Deep Learning Algorithm Intern, Autonomous Driving - 2027" style="word-break:break-word; overflow-wrap:anywhere;">Applied Deep Learning Algorithm Intern, Auton...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">China<br>Shanghai</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nvidia.wd5.myworkdayjobs.com/nvidiaexternalcareersite/job/China-Shanghai/Applied-Deep-Learning-Algorithm-Intern---Autonomous-Driving--2027_JR2030779-1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nvidia.wd5.myworkdayjobs.com/nvidiaexternalcareersite/job/US-CA-Santa-Clara/Technical-Marketing-Engineering-Intern--OpenShell-for-Robotics-on-Jetson---Summer-2027_JR2031938">↳ 🔥 <strong>Nvidia</strong></a></td>
<td title="Technical Marketing Engineering Intern, OpenShell for Robotics on Jetson - Summer 2027" style="word-break:break-word; overflow-wrap:anywhere;">Technical Marketing Engineering Intern, OpenS...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">US<br>CA<br>Santa Clara</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nvidia.wd5.myworkdayjobs.com/nvidiaexternalcareersite/job/US-CA-Santa-Clara/Technical-Marketing-Engineering-Intern--OpenShell-for-Robotics-on-Jetson---Summer-2027_JR2031938" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nvidia.wd5.myworkdayjobs.com/nvidiaexternalcareersite/job/US-CA-Santa-Clara/PhD-Research-Intern--Agentic-Cybersecurity---Summer-2027_JR2031797">↳ 🔥 <strong>Nvidia</strong></a></td>
<td title="PhD Research Intern, Agentic Cybersecurity - Summer 2027" style="word-break:break-word; overflow-wrap:anywhere;">PhD Research Intern, Agentic Cybersecurity - ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">US<br>CA<br>Santa Clara</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nvidia.wd5.myworkdayjobs.com/nvidiaexternalcareersite/job/US-CA-Santa-Clara/PhD-Research-Intern--Agentic-Cybersecurity---Summer-2027_JR2031797" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nvidia.wd5.myworkdayjobs.com/nvidiaexternalcareersite/job/US-CA-Santa-Clara/Advanced-Cooling-Research-Intern--Data-Center-Engineering---Summer-2027_JR2031616">↳ 🔥 <strong>Nvidia</strong></a></td>
<td title="Advanced Cooling Research Intern, Data Center Engineering - Summer 2027" style="word-break:break-word; overflow-wrap:anywhere;">Advanced Cooling Research Intern, Data Center...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;"><details><summary><strong>7 locations</strong></summary>US<br>CA<br>Santa Clara | US<br>TX<br>Austin | US<br>OH<br>Remote</details></td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nvidia.wd5.myworkdayjobs.com/nvidiaexternalcareersite/job/US-CA-Santa-Clara/Advanced-Cooling-Research-Intern--Data-Center-Engineering---Summer-2027_JR2031616" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nvidia.wd5.myworkdayjobs.com/nvidiaexternalcareersite/job/US-CA-Santa-Clara/Surrogate-Modeling-Intern--AI-Thermals--Fluids-and-Materials---Summer-2027_JR2031670">↳ 🔥 <strong>Nvidia</strong></a></td>
<td title="Surrogate Modeling Intern, AI Thermals, Fluids and Materials - Summer 2027" style="word-break:break-word; overflow-wrap:anywhere;">Surrogate Modeling Intern, AI Thermals, Fluid...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;"><details><summary><strong>5 locations</strong></summary>US<br>CA<br>Santa Clara | US<br>TX<br>Remote</details></td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nvidia.wd5.myworkdayjobs.com/nvidiaexternalcareersite/job/US-CA-Santa-Clara/Surrogate-Modeling-Intern--AI-Thermals--Fluids-and-Materials---Summer-2027_JR2031670" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nvidia.wd5.myworkdayjobs.com/nvidiaexternalcareersite/job/US-CA-Santa-Clara/AI-Factory-Digital-Twin-Intern---Summer-2027_JR2031587">↳ 🔥 <strong>Nvidia</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AI Factory Digital Twin Intern - Summer 2027</td>
<td style="word-break:break-word; overflow-wrap:anywhere;"><details><summary><strong>7 locations</strong></summary>US<br>CA<br>Santa Clara | US<br>OH<br>Remote | US<br>PA<br>Remote</details></td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nvidia.wd5.myworkdayjobs.com/nvidiaexternalcareersite/job/US-CA-Santa-Clara/AI-Factory-Digital-Twin-Intern---Summer-2027_JR2031587" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jll.wd1.myworkdayjobs.com/jllcareers/job/Chicago-IL/JLL-Design-Workplace-Intern_REQ551358"><strong>JLL</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">JLL Design Workplace Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Chicago<br>IL</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jll.wd1.myworkdayjobs.com/jllcareers/job/Chicago-IL/JLL-Design-Workplace-Intern_REQ551358" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jabil.wd5.myworkdayjobs.com/jabil_careers/job/Clinton-MA/Automation-Engineer--MDC--Intern_J2471651"><strong>Jabil</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Automation Engineer (MDC) Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Clinton<br>MA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jabil.wd5.myworkdayjobs.com/jabil_careers/job/Clinton-MA/Automation-Engineer--MDC--Intern_J2471651" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jabil.wd5.myworkdayjobs.com/jabil_careers/job/St-PetersburgTampa-FL/IT-Business-Engagement-Intern_J2473438">↳ <strong>Jabil</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">IT Business Engagement Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">St. Petersburg/Tampa<br>FL</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jabil.wd5.myworkdayjobs.com/jabil_careers/job/St-PetersburgTampa-FL/IT-Business-Engagement-Intern_J2473438" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jabil.wd5.myworkdayjobs.com/jabil_careers/job/Claremont-NH/Engineering-Intern_J2472167">↳ <strong>Jabil</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Claremont<br>NH</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jabil.wd5.myworkdayjobs.com/jabil_careers/job/Claremont-NH/Engineering-Intern_J2472167" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://statestreet.wd1.myworkdayjobs.com/global/job/Austin-Texas/AI-Security---Cybersecurity--Technology-Intern---Full-time-Internship--Jan--June-2027-_R-801284"><strong>State Street</strong></a></td>
<td title="AI Security &amp; Cybersecurity, Technology Intern - Full-time Internship (Jan -June 2027)" style="word-break:break-word; overflow-wrap:anywhere;">AI Security &amp; Cybersecurity, Technology Inter...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Austin<br>Texas | BOSTON | Quincy<br>Massachusetts</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://statestreet.wd1.myworkdayjobs.com/global/job/Austin-Texas/AI-Security---Cybersecurity--Technology-Intern---Full-time-Internship--Jan--June-2027-_R-801284" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://statestreet.wd1.myworkdayjobs.com/global/job/Quincy-Massachusetts/Data-Engineering---Product--Technology-Intern---Full-time-Internship--Jan---June-2027-_R-801276">↳ <strong>State Street</strong></a></td>
<td title="Data Engineering &amp; Product, Technology Intern - Full-time Internship (Jan - June 2027)" style="word-break:break-word; overflow-wrap:anywhere;">Data Engineering &amp; Product, Technology Intern...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Quincy<br>Massachusetts</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://statestreet.wd1.myworkdayjobs.com/global/job/Quincy-Massachusetts/Data-Engineering---Product--Technology-Intern---Full-time-Internship--Jan---June-2027-_R-801276" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jci.wd5.myworkdayjobs.com/jci/job/Marinette-Wisconsin-United-States-of-America/Mechanical-Engineering-Intern_WD30287910"><strong>Johnson Controls</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Mechanical Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Marinette-Wisconsin-United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jci.wd5.myworkdayjobs.com/jci/job/Marinette-Wisconsin-United-States-of-America/Mechanical-Engineering-Intern_WD30287910" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://statestreet.wd1.myworkdayjobs.com/global/job/Burlington-Massachusetts/Agentic-AI-Engineering--Technology-Intern---Full-time-Internship--Jan---June-2027-_R-801277"><strong>State Street</strong></a></td>
<td title="Agentic AI Engineering, Technology Intern - Full-time Internship (Jan - June 2027)" style="word-break:break-word; overflow-wrap:anywhere;">Agentic AI Engineering, Technology Intern - F...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Burlington Massachusetts | Quincy<br>Massachusetts</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://statestreet.wd1.myworkdayjobs.com/global/job/Burlington-Massachusetts/Agentic-AI-Engineering--Technology-Intern---Full-time-Internship--Jan---June-2027-_R-801277" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://statestreet.wd1.myworkdayjobs.com/global/job/Burlington-Massachusetts/UX-UI-Design-Intern---Full-time-Internship--Jan---June-2027-_R-801275-1">↳ <strong>State Street</strong></a></td>
<td title="UX/UI Design Intern - Full-time Internship (Jan - June 2027)" style="word-break:break-word; overflow-wrap:anywhere;">UX/UI Design Intern - Full-time Internship (J...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Burlington Massachusetts | Quincy<br>Massachusetts</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://statestreet.wd1.myworkdayjobs.com/global/job/Burlington-Massachusetts/UX-UI-Design-Intern---Full-time-Internship--Jan---June-2027-_R-801275-1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://statestreet.wd1.myworkdayjobs.com/global/job/Boston-Massachusetts/Data-Engineering---Product--Technology-Intern---Full-time-Internship--Jan---June-2027-_R-801274">↳ <strong>State Street</strong></a></td>
<td title="Data Engineering &amp; Product, Technology Intern - Full-time Internship (Jan - June 2027)" style="word-break:break-word; overflow-wrap:anywhere;">Data Engineering &amp; Product, Technology Intern...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Boston<br>Massachusetts</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://statestreet.wd1.myworkdayjobs.com/global/job/Boston-Massachusetts/Data-Engineering---Product--Technology-Intern---Full-time-Internship--Jan---June-2027-_R-801274" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://statestreet.wd1.myworkdayjobs.com/global/job/Cambridge-Massachusetts/AI-Engineering-Intern---Full-time-Internship--Jan---June-2027-_R-801273">↳ <strong>State Street</strong></a></td>
<td title="AI Engineering Intern - Full-time Internship (Jan - June 2027)" style="word-break:break-word; overflow-wrap:anywhere;">AI Engineering Intern - Full-time Internship ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Cambridge<br>Massachusetts</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://statestreet.wd1.myworkdayjobs.com/global/job/Cambridge-Massachusetts/AI-Engineering-Intern---Full-time-Internship--Jan---June-2027-_R-801273" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://statestreet.wd1.myworkdayjobs.com/global/job/Boston-Massachusetts/Software-Engineering-Intern---Full-time-Internship--Jan---June-2027-_R-801272">↳ <strong>State Street</strong></a></td>
<td title="Software Engineering Intern - Full-time Internship (Jan - June 2027)" style="word-break:break-word; overflow-wrap:anywhere;">Software Engineering Intern - Full-time Inter...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Boston<br>Massachusetts</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://statestreet.wd1.myworkdayjobs.com/global/job/Boston-Massachusetts/Software-Engineering-Intern---Full-time-Internship--Jan---June-2027-_R-801272" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://statestreet.wd1.myworkdayjobs.com/global/job/Quincy-Massachusetts/Software-Engineering-Intern---Full-time-Internship--Jan---June-2027-_R-801238">↳ <strong>State Street</strong></a></td>
<td title="Software Engineering Intern - Full-time Internship (Jan - June 2027)" style="word-break:break-word; overflow-wrap:anywhere;">Software Engineering Intern - Full-time Inter...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Quincy<br>Massachusetts</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://statestreet.wd1.myworkdayjobs.com/global/job/Quincy-Massachusetts/Software-Engineering-Intern---Full-time-Internship--Jan---June-2027-_R-801238" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://micron.wd1.myworkdayjobs.com/external/job/Boise-ID---Main-Site/Intern-TSE-KEG-Engineer_JR119358"><strong>Micron</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern - TSE KEG Engineer</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Boise<br>ID - Main Site</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://micron.wd1.myworkdayjobs.com/external/job/Boise-ID---Main-Site/Intern-TSE-KEG-Engineer_JR119358" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://citi.wd5.myworkdayjobs.com/2/job/Belfast--United-Kingdom/Human-Resources---Full-Time-Analyst--United-Kingdom---Belfast--2027--2026-Summer-Intern-Converts-Only-_261016957"><strong>CITI</strong></a></td>
<td title="Human Resources - Full-Time Analyst, United Kingdom - Belfast, 2027 (2026 Summer Intern Converts Only)" style="word-break:break-word; overflow-wrap:anywhere;">Human Resources - Full-Time Analyst, United K...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Belfast  United Kingdom</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://citi.wd5.myworkdayjobs.com/2/job/Belfast--United-Kingdom/Human-Resources---Full-Time-Analyst--United-Kingdom---Belfast--2027--2026-Summer-Intern-Converts-Only-_261016957" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://pwc.wd3.myworkdayjobs.com/nonpublic_postings/job/Prague/Data-Engineer-Intern_742242WD" title="Pwc Nonpublic Postings"><strong>Pwc Nonpublic Pos...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Data Engineer Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Prague</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://pwc.wd3.myworkdayjobs.com/nonpublic_postings/job/Prague/Data-Engineer-Intern_742242WD" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://globalhr.wd5.myworkdayjobs.com/rec_rtx_ext_gateway/job/US-PR-SANTA-ISABEL-B1--Felicia-Industrial-Park---St-B1--BLDG-1/Jr-Business-Analyst_01893358"><strong>RTX</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Entry level- Business Analyst (Puerto Rico)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">US-PR-SANTA ISABEL-B1 ~ Felicia Industrial Park - St B1 ~ BLDG 1 | US-PR-AGUADILLA-110 ~ Rd 110 N Km 28.8 ~ RD110</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://globalhr.wd5.myworkdayjobs.com/rec_rtx_ext_gateway/job/US-PR-SANTA-ISABEL-B1--Felicia-Industrial-Park---St-B1--BLDG-1/Jr-Business-Analyst_01893358" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://globalhr.wd5.myworkdayjobs.com/rec_rtx_ext_gateway/job/US-IA-CEDAR-RAPIDS-105--400-Collins-Rd-NE--BLDG-105/IMAT-Systems-Engineering-Co-op--Summer-Fall-2027-_01895078">↳ <strong>RTX</strong></a></td>
<td title="IMAT Systems Engineering Co-op (Summer/Fall 2027)" style="word-break:break-word; overflow-wrap:anywhere;">IMAT Systems Engineering Co-op (Summer/Fall 2...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">US-IA-CEDAR RAPIDS-105 ~ 400 Collins Rd NE ~ BLDG 105</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://globalhr.wd5.myworkdayjobs.com/rec_rtx_ext_gateway/job/US-IA-CEDAR-RAPIDS-105--400-Collins-Rd-NE--BLDG-105/IMAT-Systems-Engineering-Co-op--Summer-Fall-2027-_01895078" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://boeing.wd1.myworkdayjobs.com/external_subsidiary/job/USA---Ridley-Park-PA/CH-47-Entry-Level-Engineering-Data-Specialist_JR2026530210"><strong>Boeing</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">CH-47 Entry Level Engineering Data Specialist</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">USA - Ridley Park<br>PA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://boeing.wd1.myworkdayjobs.com/external_subsidiary/job/USA---Ridley-Park-PA/CH-47-Entry-Level-Engineering-Data-Specialist_JR2026530210" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://boeing.wd1.myworkdayjobs.com/external_subsidiary/job/USA---Heath-OH/Entry-Level-Product-Repair-Mod-Technician_JR2026530537-1">↳ <strong>Boeing</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Entry-Level Product Repair/Mod Technician</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">USA - Heath<br>OH</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://boeing.wd1.myworkdayjobs.com/external_subsidiary/job/USA---Heath-OH/Entry-Level-Product-Repair-Mod-Technician_JR2026530537-1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://boeing.wd1.myworkdayjobs.com/external_subsidiary/job/USA---El-Segundo-CA/Mission-Operations-Engineer--Entry-Level-or-Associate----Millennium-Space-Systems_JR2026531340">↳ <strong>Boeing</strong></a></td>
<td title="Mission Operations Engineer (Entry-Level or Associate) - Millennium Space Systems" style="word-break:break-word; overflow-wrap:anywhere;">Mission Operations Engineer (Entry-Level or A...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">USA - El Segundo<br>CA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://boeing.wd1.myworkdayjobs.com/external_subsidiary/job/USA---El-Segundo-CA/Mission-Operations-Engineer--Entry-Level-or-Associate----Millennium-Space-Systems_JR2026531340" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://hitachi.wd1.myworkdayjobs.com/hitachi/job/DEAI-DS-VN-Ho-Chi-Minh-City---Helios-Building/AI-Driven-Full-Stack-Intern_R0148645"><strong>Hitachi</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AI-Driven Full Stack Intern (C#/.NET)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">(DEAI DS) VN Ho Chi Minh City - Helios Building</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://hitachi.wd1.myworkdayjobs.com/hitachi/job/DEAI-DS-VN-Ho-Chi-Minh-City---Helios-Building/AI-Driven-Full-Stack-Intern_R0148645" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://msd.wd5.myworkdayjobs.com/searchjobs/job/USA---New-Jersey---Rahway/XMLNAME-2027-Future-Talent-Program---Global-Security---Aviation-Group-Advocacy---Awareness---Intern_R431524"><strong>Merck Co</strong></a></td>
<td title="2027 Future Talent Program - Global Security &amp; Aviation Group Advocacy &amp; Awareness - Intern" style="word-break:break-word; overflow-wrap:anywhere;">2027 Future Talent Program - Global Security ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">USA - New Jersey - Rahway</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://msd.wd5.myworkdayjobs.com/searchjobs/job/USA---New-Jersey---Rahway/XMLNAME-2027-Future-Talent-Program---Global-Security---Aviation-Group-Advocacy---Awareness---Intern_R431524" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://msd.wd5.myworkdayjobs.com/searchjobs/job/USA---New-Jersey---Rahway/XMLNAME-2027-Future-Talent-Program---Global-Security-and-Enterprise-Resilience---Intern_R431528">↳ <strong>Merck Co</strong></a></td>
<td title="2027 Future Talent Program - Global Security and Enterprise Resilience - Intern" style="word-break:break-word; overflow-wrap:anywhere;">2027 Future Talent Program - Global Security ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">USA - New Jersey - Rahway</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://msd.wd5.myworkdayjobs.com/searchjobs/job/USA---New-Jersey---Rahway/XMLNAME-2027-Future-Talent-Program---Global-Security-and-Enterprise-Resilience---Intern_R431528" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://cox.wd1.myworkdayjobs.com/cox_external_career_site_1/job/Paducah-KY/Entry-Level-Mobile-Diesel-Mechanic_R202686160"><strong>COX</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Entry Level Mobile Diesel Mechanic</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Paducah KY</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://cox.wd1.myworkdayjobs.com/cox_external_career_site_1/job/Paducah-KY/Entry-Level-Mobile-Diesel-Mechanic_R202686160" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://motorolasolutions.wd5.myworkdayjobs.com/careers/job/Greater-Chicago-Area/Upgrade-Operations-Engineering-Intern---Summer-2027_R71547"><strong>Motorola Solutions</strong></a></td>
<td title="Upgrade Operations Engineering Intern - Summer 2027" style="word-break:break-word; overflow-wrap:anywhere;">Upgrade Operations Engineering Intern - Summe...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Greater Chicago Area | Schaumburg<br>IL</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://motorolasolutions.wd5.myworkdayjobs.com/careers/job/Greater-Chicago-Area/Upgrade-Operations-Engineering-Intern---Summer-2027_R71547" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://motorolasolutions.wd5.myworkdayjobs.com/careers/job/Bangalore-offsite-India/GenAI---Machine-Learning-Intern_R69256">↳ <strong>Motorola Solutions</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">GenAI &amp; Machine Learning Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Bangalore offsite<br>India</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://motorolasolutions.wd5.myworkdayjobs.com/careers/job/Bangalore-offsite-India/GenAI---Machine-Learning-Intern_R69256" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://motorolasolutions.wd5.myworkdayjobs.com/careers/job/Krakow-Poland/Intern-Frontend-Developer_R71621">↳ <strong>Motorola Solutions</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern Frontend Developer</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Krakow<br>Poland</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://motorolasolutions.wd5.myworkdayjobs.com/careers/job/Krakow-Poland/Intern-Frontend-Developer_R71621" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://motorolasolutions.wd5.myworkdayjobs.com/careers/job/Ho-Chi-Minh-Vietnam/System-Development-Engineer-Intern_R71665-1">↳ <strong>Motorola Solutions</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">System Development Engineer Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Ho Chi Minh<br>Vietnam</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://motorolasolutions.wd5.myworkdayjobs.com/careers/job/Ho-Chi-Minh-Vietnam/System-Development-Engineer-Intern_R71665-1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://analogdevices.wd1.myworkdayjobs.com/external/job/US-MA-Wilmington/Finance-and-Analytics-AI-Intern_R2610082"><strong>Analog Devices</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Finance and Analytics AI Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">US<br>MA<br>Wilmington</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://analogdevices.wd1.myworkdayjobs.com/external/job/US-MA-Wilmington/Finance-and-Analytics-AI-Intern_R2610082" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://campingworld.wd5.myworkdayjobs.com/jobs/job/Chicago-IL/Data-Analyst-Intern_26_09300"><strong>Camping World</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Data Analyst Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Chicago<br>IL</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://campingworld.wd5.myworkdayjobs.com/jobs/job/Chicago-IL/Data-Analyst-Intern_26_09300" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://bristolmyerssquibb.wd5.myworkdayjobs.com/bms/job/Devens---MA---US/Devens-Fall-Co-op-Program--STEM-_R1609601"><strong>Bristol Myers Squibb</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Devens Fall Co-op Program (Engineering)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Devens - MA - US</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://bristolmyerssquibb.wd5.myworkdayjobs.com/bms/job/Devens---MA---US/Devens-Fall-Co-op-Program--STEM-_R1609601" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://regeneron.wd1.myworkdayjobs.com/careers/job/TARRYTOWN/Process-Development-Engineer-1--Co-op-Conversion_R53808"><strong>Regeneron</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Process Development Engineer 1, Co-op Conversion</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">TARRYTOWN</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://regeneron.wd1.myworkdayjobs.com/careers/job/TARRYTOWN/Process-Development-Engineer-1--Co-op-Conversion_R53808" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://regeneron.wd1.myworkdayjobs.com/careers/job/TARRYTOWN/Process-Development-Engineer-I--Co-op-Conversion_R53807">↳ <strong>Regeneron</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Process Development Engineer I, Co-op Conversion</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">TARRYTOWN</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://regeneron.wd1.myworkdayjobs.com/careers/job/TARRYTOWN/Process-Development-Engineer-I--Co-op-Conversion_R53807" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://autonation.wd5.myworkdayjobs.com/careers/job/AutoNation-Headquarters/Intern---Security-Architecture--Engineering-and-Operations_JR2026153034"><strong>Autonation</strong></a></td>
<td title="IT Intern - Security Architecture, Engineering and Operations" style="word-break:break-word; overflow-wrap:anywhere;">IT Intern - Security Architecture, Engineerin...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AutoNation Headquarters</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://autonation.wd5.myworkdayjobs.com/careers/job/AutoNation-Headquarters/Intern---Security-Architecture--Engineering-and-Operations_JR2026153034" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://wustl.wd1.myworkdayjobs.com/external/job/Washington-University-Medical-Campus/Research-Assistant---Pathology---Immunology_JR99314"><strong>Wustl</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant - Pathology &amp; Immunology</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Washington University Medical Campus</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://wustl.wd1.myworkdayjobs.com/external/job/Washington-University-Medical-Campus/Research-Assistant---Pathology---Immunology_JR99314" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://utaustin.wd1.myworkdayjobs.com/utstaff/job/AUSTIN-TX/Research-Assistant_R_00050499" title="University Of Texas At Austin Staff"><strong>University Of Tex...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AUSTIN<br>TX</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://utaustin.wd1.myworkdayjobs.com/utstaff/job/AUSTIN-TX/Research-Assistant_R_00050499" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://lesley.wd503.myworkdayjobs.com/Lesley_University_Careers/job/No-Office-Location/Adjunct-Faculty---CHIST-2330--Empire---Equality-in-the-United-States-from-1865--Fall-Semester-2026--Tuesday---Fridays-from-11-10am---12-35pm--On-Campus_JR101833"><strong>Lesley University</strong></a></td>
<td title="Adjunct Faculty - CHIST 2330: Equality &amp; (In)Justice - Games in US History from 1865; Spring Semester 2027; In-Person, On-Campus" style="word-break:break-word; overflow-wrap:anywhere;">Adjunct Faculty - CHIST 2330: Equality &amp; (In)...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">No Office Location</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://lesley.wd503.myworkdayjobs.com/Lesley_University_Careers/job/No-Office-Location/Adjunct-Faculty---CHIST-2330--Empire---Equality-in-the-United-States-from-1865--Fall-Semester-2026--Tuesday---Fridays-from-11-10am---12-35pm--On-Campus_JR101833" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://pipersandler.wd501.myworkdayjobs.com/Piper_Sandler_Careers/job/Chicago-IL/Equity-Research-Intern---Healthcare-Biotechnology_R-100837"><strong>Piper Sandler</strong></a></td>
<td title="Equity Research Intern - Healthcare Biotechnology" style="word-break:break-word; overflow-wrap:anywhere;">Equity Research Intern - Healthcare Biotechno...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Chicago<br>IL</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://pipersandler.wd501.myworkdayjobs.com/Piper_Sandler_Careers/job/Chicago-IL/Equity-Research-Intern---Healthcare-Biotechnology_R-100837" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://liberty.wd5.myworkdayjobs.com/lu_job_board_staff/job/Lynchburg-VA/IT-Helpdesk-Campus-Support---IT-Support-Specialist-I_R0013616"><strong>Staff Jobs At Lu</strong></a></td>
<td title="IT Helpdesk Campus Support - IT Support Specialist I" style="word-break:break-word; overflow-wrap:anywhere;">IT Helpdesk Campus Support - IT Support Speci...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Lynchburg<br>VA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://liberty.wd5.myworkdayjobs.com/lu_job_board_staff/job/Lynchburg-VA/IT-Helpdesk-Campus-Support---IT-Support-Specialist-I_R0013616" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://ensigninfosecurity.wd3.myworkdayjobs.com/ensign_careers/job/Singapore/Intern--SOC-Analyst_JOBREQ-0003750"><strong>Ensign Infosecurity</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern, SOC Analyst</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://ensigninfosecurity.wd3.myworkdayjobs.com/ensign_careers/job/Singapore/Intern--SOC-Analyst_JOBREQ-0003750" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://ngc.wd1.myworkdayjobs.com/northrop_grumman_external_site/job/United-States-California-Redondo-Beach/XMLNAME-2027-Network-Automation-Intern_R10262921"><strong>Northrop Grumman</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">2027 Network Automation Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">United States-California-Redondo Beach</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://ngc.wd1.myworkdayjobs.com/northrop_grumman_external_site/job/United-States-California-Redondo-Beach/XMLNAME-2027-Network-Automation-Intern_R10262921" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://tamus.wd1.myworkdayjobs.com/system-wide_external/job/College-Station-TX/Research-Assistant_R-099783-3" title="Tamus System Wide External"><strong>Tamus System Wide...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Assistant</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">College Station<br>TX</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://tamus.wd1.myworkdayjobs.com/system-wide_external/job/College-Station-TX/Research-Assistant_R-099783-3" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://tranetechnologies.wd12.myworkdayjobs.com/Trane_Technologies_Careers/job/Grand-Rapids-Michigan/Controls-Engineer-Co-op_JR-21542"><strong>Trane Technologies</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Controls Engineer Co-op</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Grand Rapids<br>Michigan</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://tranetechnologies.wd12.myworkdayjobs.com/Trane_Technologies_Careers/job/Grand-Rapids-Michigan/Controls-Engineer-Co-op_JR-21542" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://accenture.wd103.myworkdayjobs.com/accenturecareers/job/IL---Chicago/Entry-Level-Technology-Development-Program---Full-Time-AI-Native-Analyst---NAELFY27_R00372691"><strong>Accenture</strong></a></td>
<td title="Entry Level Technology Development Program - Full-Time AI Native Analyst - NAELFY27" style="word-break:break-word; overflow-wrap:anywhere;">Entry Level Technology Development Program - ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;"><details><summary><strong>29 locations</strong></summary>IL - Chicago | Minneapolis<br>333 S 7th<br>Corp | Morristown<br>1 Speedwell Ave<br>Corp | San Francisco<br>415 Mission Street<br>Corp | Dallas<br>5205 N OConnor Las Colinas<br>Corp | Boston<br>888 Boylston<br>Corp | Philadelphia<br>2001 Market St<br>Corp | Austin<br>323 Congress Avenue<br>Corp | Los Angeles<br>6181 W Centinela Ave<br>Corp | Charlotte<br>1120 S Tryon St.<br>Corp | Seattle<br>1191 2nd Avenue<br>Corp | Atlanta<br>75 Fifth<br>Corp | Arlington<br>1201 Wilson<br>Corp | Houston<br>1301 Fannin<br>Corp | Detroit<br>1240 Woodward<br>Corp</details></td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://accenture.wd103.myworkdayjobs.com/accenturecareers/job/IL---Chicago/Entry-Level-Technology-Development-Program---Full-Time-AI-Native-Analyst---NAELFY27_R00372691" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://amat.wd1.myworkdayjobs.com/external/job/Santa-ClaraCA/Summer-2027-AI-Machine-Learning-Engineering-Intern--Master-s-PhD--Santa-Clara--CA-_R2635961"><strong>Applied Materials</strong></a></td>
<td title="Summer 2027 AI/Machine Learning Engineering Intern- Master&#x27;s/PhD (Santa Clara, CA)" style="word-break:break-word; overflow-wrap:anywhere;">Summer 2027 AI/Machine Learning Engineering I...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Santa Clara<br>CA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://amat.wd1.myworkdayjobs.com/external/job/Santa-ClaraCA/Summer-2027-AI-Machine-Learning-Engineering-Intern--Master-s-PhD--Santa-Clara--CA-_R2635961" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://slihrms.wd3.myworkdayjobs.com/careers/job/USFLTampa4030-West-Boy-Scout-Boulevard/Water-Resources-Engineering-Intern---Summer-2027_R-173929"><strong>Atkinsr Alis</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Water Resources Engineering Intern - Summer 2027</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">US.FL.Tampa.4030 West Boy Scout Boulevard</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://slihrms.wd3.myworkdayjobs.com/careers/job/USFLTampa4030-West-Boy-Scout-Boulevard/Water-Resources-Engineering-Intern---Summer-2027_R-173929" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nvidia.eightfold.ai/careers/job/893399358779"><strong>Nvidia Corporation</strong></a></td>
<td title="Surrogate Modeling Intern, AI Thermals, Fluids and Materials - Summer 2027" style="word-break:break-word; overflow-wrap:anywhere;">Surrogate Modeling Intern, AI Thermals, Fluid...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;"><details><summary><strong>4 locations</strong></summary>Santa Clara<br>CA<br>US; TX<br>States</details></td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nvidia.eightfold.ai/careers/job/893399358779" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nvidia.eightfold.ai/careers/job/893399358776">↳ <strong>Nvidia Corporation</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AI Factory Digital Twin Intern - Summer 2027</td>
<td style="word-break:break-word; overflow-wrap:anywhere;"><details><summary><strong>5 locations</strong></summary>Santa Clara<br>CA<br>US; OH<br>US; PA<br>States</details></td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nvidia.eightfold.ai/careers/job/893399358776" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.roche.com/global/en/job/202612-132355"><strong>Roche</strong></a></td>
<td title="Gen AI &amp; Knowledge Systems Intern (Lab Digitalization)" style="word-break:break-word; overflow-wrap:anywhere;">Gen AI &amp; Knowledge Systems Intern (Lab Digita...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Petaling Jaya<br>Selangor<br>Malaysia</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.roche.com/global/en/job/202612-132355" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.roche.com/global/en/job/202612-132334">↳ <strong>Roche</strong></a></td>
<td title="2027 Summer Intern - Molecular Lab Research &amp; Early Development" style="word-break:break-word; overflow-wrap:anywhere;">2027 Summer Intern - Molecular Lab Research &amp;...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Pleasanton<br>California<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.roche.com/global/en/job/202612-132334" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nvidia.eightfold.ai/careers/job/893399308505"><strong>Nvidia Corporation</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Mixed Signal Design Engineer (RDSS Intern)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;"><details><summary><strong>4 locations</strong></summary>Taipei City<br>TW; Hsinchu<br>Hsinchu City<br>Taiwan</details></td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nvidia.eightfold.ai/careers/job/893399308505" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nvidia.eightfold.ai/careers/job/893399327306">↳ <strong>Nvidia Corporation</strong></a></td>
<td title="Software Engineering Intern, Cosmos Engineering - 2027" style="word-break:break-word; overflow-wrap:anywhere;">Software Engineering Intern, Cosmos Engineeri...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;"><details><summary><strong>5 locations</strong></summary>Hanoi<br>Hanoi<br>VN; Ho Chi Minh City<br>Ho Chi Minh City<br>Vietnam</details></td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nvidia.eightfold.ai/careers/job/893399327306" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nvidia.eightfold.ai/careers/job/893398960965">↳ <strong>Nvidia Corporation</strong></a></td>
<td title="Applied Deep Learning Algorithm Intern, Autonomous Driving - 2027" style="word-break:break-word; overflow-wrap:anywhere;">Applied Deep Learning Algorithm Intern, Auton...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Shanghai<br>Shanghai<br>China</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nvidia.eightfold.ai/careers/job/893398960965" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nvidia.eightfold.ai/careers/job/893399327305">↳ <strong>Nvidia Corporation</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AI Acceleration and Optimization Intern - 2027</td>
<td style="word-break:break-word; overflow-wrap:anywhere;"><details><summary><strong>5 locations</strong></summary>Hanoi<br>Hanoi<br>VN; Ho Chi Minh City<br>Ho Chi Minh City<br>Vietnam</details></td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nvidia.eightfold.ai/careers/job/893399327305" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nvidia.eightfold.ai/careers/job/893399358774">↳ <strong>Nvidia Corporation</strong></a></td>
<td title="Advanced Cooling Research Intern, Data Center Engineering - Summer 2027" style="word-break:break-word; overflow-wrap:anywhere;">Advanced Cooling Research Intern, Data Center...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;"><details><summary><strong>6 locations</strong></summary>Santa Clara<br>CA<br>US; Austin<br>TX<br>US; OH<br>States</details></td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nvidia.eightfold.ai/careers/job/893399358774" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nvidia.eightfold.ai/careers/job/893399358713">↳ <strong>Nvidia Corporation</strong></a></td>
<td title="Technical Marketing Engineering Intern, OpenShell for Robotics on Jetson - Summer 2027" style="word-break:break-word; overflow-wrap:anywhere;">Technical Marketing Engineering Intern, OpenS...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Santa Clara<br>CA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nvidia.eightfold.ai/careers/job/893399358713" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nvidia.eightfold.ai/careers/job/893399358704">↳ <strong>Nvidia Corporation</strong></a></td>
<td title="PhD Research Intern, Agentic Cybersecurity - Summer 2027" style="word-break:break-word; overflow-wrap:anywhere;">PhD Research Intern, Agentic Cybersecurity - ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Santa Clara<br>CA<br>States</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nvidia.eightfold.ai/careers/job/893399358704" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.gehealthcare.com/global/en/job/R4050762"><strong>GE HealthCare</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Graduate Engineer Trainee</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Bengaluru<br>Karnātaka<br>India</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.gehealthcare.com/global/en/job/R4050762" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.fisglobal.com/us/en/job/JR0310464"><strong>FIS</strong></a></td>
<td title="Intern, MBA Financial Analyst, FIS University Program" style="word-break:break-word; overflow-wrap:anywhere;">Intern, MBA Financial Analyst, FIS University...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Jacksonville<br>Florida<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.fisglobal.com/us/en/job/JR0310464" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://bloomberg.wd1.myworkdayjobs.com/Bloombergindustrygroup_External_Career_Site/job/Arlington-VA---1801-S-Bell-INDG/Data-Analyst-Intern_145487"><strong>Bloomberg</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Data Analyst Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Arlington<br>VA - 1801 S Bell (INDG)</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://bloomberg.wd1.myworkdayjobs.com/Bloombergindustrygroup_External_Career_Site/job/Arlington-VA---1801-S-Bell-INDG/Data-Analyst-Intern_145487" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.geaerospace.com/global/en/job/R5044741"><strong>Ge Aerospace</strong></a></td>
<td title="GE Aerospace Research - Mechanical Components and Systems Internship, 2027" style="word-break:break-word; overflow-wrap:anywhere;">GE Aerospace Research - Mechanical Components...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Niskayuna<br>New York<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.geaerospace.com/global/en/job/R5044741" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.geaerospace.com/global/en/job/R5044764">↳ <strong>Ge Aerospace</strong></a></td>
<td title="GE Aerospace Research - Advanced Manufacturing Lab - Inspection Technologies, 2027 Internship" style="word-break:break-word; overflow-wrap:anywhere;">GE Aerospace Research - Advanced Manufacturin...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Niskayuna<br>New York<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.geaerospace.com/global/en/job/R5044764" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.geaerospace.com/global/en/job/R5044766">↳ <strong>Ge Aerospace</strong></a></td>
<td title="GE Aerospace Research - Advanced Manufacturing Lab - Ultrasonic Inspection and Signal Processing, 2027 Internship" style="word-break:break-word; overflow-wrap:anywhere;">GE Aerospace Research - Advanced Manufacturin...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Niskayuna<br>New York<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.geaerospace.com/global/en/job/R5044766" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.drivenbrands.com/us/en/job/JR131889"><strong>Driven Brands</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">IT Project Management Summer Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Charlotte<br>North Carolina<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.drivenbrands.com/us/en/job/JR131889" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.ebayinc.com/us/en/job/R0077961"><strong>EBAY</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern SWE, Cloud DB &amp; Storage</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Dublin<br>Dublin<br>Ireland</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.ebayinc.com/us/en/job/R0077961" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://citi.eightfold.ai/careers/job/859039585969"><strong>CITI</strong></a></td>
<td title="Human Resources - Full-Time Analyst, United Kingdom - Belfast, 2027 (2026 Summer Intern Converts Only)" style="word-break:break-word; overflow-wrap:anywhere;">Human Resources - Full-Time Analyst, United K...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Belfast<br>Northern Ireland<br>Kingdom</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://citi.eightfold.ai/careers/job/859039585969" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://marmon.wd501.myworkdayjobs.com/Marmon_Internships/job/Chicago-IL/ERP-Data-Reporting-Intern_JR0000047462"><strong>Marmon</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">ERP Data Reporting Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Chicago<br>IL</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://marmon.wd501.myworkdayjobs.com/Marmon_Internships/job/Chicago-IL/ERP-Data-Reporting-Intern_JR0000047462" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://frostbank.wd5.myworkdayjobs.com/external/job/San-Antonio-TX---One-Frost/College-Intern---Security-Analyst_R262434"><strong>Frost Bank</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">College Intern - Security Analyst</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">San Antonio<br>TX - One Frost</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://frostbank.wd5.myworkdayjobs.com/external/job/San-Antonio-TX---One-Frost/College-Intern---Security-Analyst_R262434" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://surbanajurong.wd3.myworkdayjobs.com/careersatsmec/job/Gold-Coast/Graduate-Engineer---ITS-and-Electrical--Roads---Highways_JR120305"><strong>Surbana Jurong</strong></a></td>
<td title="Graduate Engineer - ITS and Electrical, Roads &amp; Highways" style="word-break:break-word; overflow-wrap:anywhere;">Graduate Engineer - ITS and Electrical, Roads...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Gold Coast</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://surbanajurong.wd3.myworkdayjobs.com/careersatsmec/job/Gold-Coast/Graduate-Engineer---ITS-and-Electrical--Roads---Highways_JR120305" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://surbanajurong.wd3.myworkdayjobs.com/careersatsmec/job/Sydney/Graduate-Engineers--Civil-Engineering--Feb-2027-Program-_JR120460">↳ <strong>Surbana Jurong</strong></a></td>
<td title="Graduate Engineers- Civil Engineering (Feb 2027 Program)" style="word-break:break-word; overflow-wrap:anywhere;">Graduate Engineers- Civil Engineering (Feb 20...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Sydney | Brisbane | Perth | Melbourne</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://surbanajurong.wd3.myworkdayjobs.com/careersatsmec/job/Sydney/Graduate-Engineers--Civil-Engineering--Feb-2027-Program-_JR120460" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://rlicorp.wd1.myworkdayjobs.com/rli_corp_careers/job/Peoria-IL/Data-Scientist-Intern---Peoria--IL--Summer-2027-_R1935"><strong>Rli Corp</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Data Scientist Intern - Peoria, IL (Summer 2027)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Peoria<br>IL</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://rlicorp.wd1.myworkdayjobs.com/rli_corp_careers/job/Peoria-IL/Data-Scientist-Intern---Peoria--IL--Summer-2027-_R1935" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://pru.wd5.myworkdayjobs.com/careers/job/Letterkenny-Ireland/Intern---Technology-1_R-125596-1"><strong>Prudential Financial</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Technology Intern - PGIM Ireland</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Letterkenny<br>Ireland</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://pru.wd5.myworkdayjobs.com/careers/job/Letterkenny-Ireland/Intern---Technology-1_R-125596-1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.marsh.com/global/en/job/R_375598"><strong>Marsh</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern - AI Research and Development Analyst</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Kuala Lumpur<br>Selangor<br>Malaysia</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.marsh.com/global/en/job/R_375598" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://capitaland.wd3.myworkdayjobs.com/capitalandgroup/job/Singapore-Central-Singapore/Intern--Finance-Transformation--AI---Analytics_JR005104-1"><strong>Capitaland</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern, Finance Transformation, AI &amp; Analytics</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Singapore<br>Central Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://capitaland.wd3.myworkdayjobs.com/capitalandgroup/job/Singapore-Central-Singapore/Intern--Finance-Transformation--AI---Analytics_JR005104-1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://career17.sapsf.com/sfcareer/jobreqcareer?jobId=14438&amp;company=investorsgP"><strong>Ig Wealth Management</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Summer Intern 2027 - AI Internship Program</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Manitoba|Ontario<br>Canada</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://career17.sapsf.com/sfcareer/jobreqcareer?jobId=14438&amp;company=investorsgP" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://entrust.wd1.myworkdayjobs.com/entrustcareers/job/United-States---Shakopee-MN-GHQ/Mechanical-Engineering-Co-Op_R004415"><strong>Entrust</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Mechanical Engineering Co-Op</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">United States - Shakopee<br>MN (GHQ)</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://entrust.wd1.myworkdayjobs.com/entrustcareers/job/United-States---Shakopee-MN-GHQ/Mechanical-Engineering-Co-Op_R004415" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://marvell.wd1.myworkdayjobs.com/MarvellCareers2/job/Santa-Clara-CA/Test-Engineering-Intern--MS---Summer-2027_2604002" title="Marvell Marvellcareers2"><strong>Marvell Marvellca...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Test Engineering Intern, MS - Summer 2027</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Santa Clara<br>CA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://marvell.wd1.myworkdayjobs.com/MarvellCareers2/job/Santa-Clara-CA/Test-Engineering-Intern--MS---Summer-2027_2604002" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://marvell.wd1.myworkdayjobs.com/MarvellCareers2/job/Bangalore/Physical-Design-Intern--Master-s-Degree_2604263" title="Marvell Marvellcareers2">↳ <strong>Marvell Marvellca...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Physical Design Intern- Master&#x27;s Degree</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Bangalore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://marvell.wd1.myworkdayjobs.com/MarvellCareers2/job/Bangalore/Physical-Design-Intern--Master-s-Degree_2604263" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://career2.successfactors.eu/sfcareer/jobreqcareer?jobId=787344&amp;company=Ericsson"><strong>Ericsson</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Services Professional Intern IT - SENA</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Distrito Capital|Cundinamarca<br>Colombia</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://career2.successfactors.eu/sfcareer/jobreqcareer?jobId=787344&amp;company=Ericsson" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://rockwellautomation.wd1.myworkdayjobs.com/External-Rockwell-Automation-Early-Careers/job/Pune-India/Engineering-Intern_R26-9475" title="Rockwell Automation External Rockwell Automation Early Careers"><strong>Rockwell Automati...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Pune<br>India | Noida<br>India</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://rockwellautomation.wd1.myworkdayjobs.com/External-Rockwell-Automation-Early-Careers/job/Pune-India/Engineering-Intern_R26-9475" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://xcelenergy.wd1.myworkdayjobs.com/external/job/Denver-CO-80205/System-Protection-Engineering-Intern--CO_JR115752-1"><strong>Xcel Energy</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">System Protection Engineering Intern- CO</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Denver<br>CO<br>80205</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://xcelenergy.wd1.myworkdayjobs.com/external/job/Denver-CO-80205/System-Protection-Engineering-Intern--CO_JR115752-1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://rockwellautomation.wd1.myworkdayjobs.com/External-Rockwell-Automation-Early-Careers/job/Bengaluru-India/Engineering-Intern_R26-9269" title="Rockwell Automation External Rockwell Automation Early Careers"><strong>Rockwell Automati...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Bengaluru<br>India | Hyderabad<br>India</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://rockwellautomation.wd1.myworkdayjobs.com/External-Rockwell-Automation-Early-Careers/job/Bengaluru-India/Engineering-Intern_R26-9269" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://awepeople.wd3.myworkdayjobs.com/external_careers/job/Reading-area/Engineering-Early-Careers-Team-Leader_R32795-1"><strong>Awe Plc</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Engineering Early Careers Team Leader</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Reading area</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://awepeople.wd3.myworkdayjobs.com/external_careers/job/Reading-area/Engineering-Early-Careers-Team-Leader_R32795-1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://qualcomm.eightfold.ai/careers/job/446722367577"><strong>Qualcomm</strong></a></td>
<td title="FY27 Intern - Artificial Intelligence Internship: PhD Student Level, Barcelona" style="word-break:break-word; overflow-wrap:anywhere;">FY27 Intern - Artificial Intelligence Interns...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Spain</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://qualcomm.eightfold.ai/careers/job/446722367577" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://nelnet.wd1.myworkdayjobs.com/mynelnet/job/Lincoln-NE/Instructional-Design-E-Learning-Specialist--Campus-Guard_R23517"><strong>Nelnet</strong></a></td>
<td title="Instructional Design/E-Learning Specialist- Campus Guard" style="word-break:break-word; overflow-wrap:anywhere;">Instructional Design/E-Learning Specialist- C...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;"><details><summary><strong>4 locations</strong></summary>Lincoln<br>NE | Madison<br>WI | Centennial<br>CO</details></td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://nelnet.wd1.myworkdayjobs.com/mynelnet/job/Lincoln-NE/Instructional-Design-E-Learning-Specialist--Campus-Guard_R23517" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://bridgestone.wd5.myworkdayjobs.com/external/job/Lake-Charles/Chemical-Engineering-Intern_2026_30582"><strong>Bridgestone</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Chemical Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Lake Charles</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://bridgestone.wd5.myworkdayjobs.com/external/job/Lake-Charles/Chemical-Engineering-Intern_2026_30582" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://qualcomm.eightfold.ai/careers/job/446722756792"><strong>Qualcomm</strong></a></td>
<td title="FY27 Intern - Firmware Engineer Intern | 5G/6G Modem FW/RF - Hod Hasharon" style="word-break:break-word; overflow-wrap:anywhere;">FY27 Intern - Firmware Engineer Intern | 5G/6...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Haifa<br>Haifa District<br>IL</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://qualcomm.eightfold.ai/careers/job/446722756792" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://challengemfg.wd503.myworkdayjobs.com/challenge-mfg_careers/job/Walker-MI/Financial-Analyst---Rotational_R1617" title="Challenge Mfg Holdings Inc"><strong>Challenge Mfg Hol...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Financial Analyst - Rotational</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Walker<br>MI</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://challengemfg.wd503.myworkdayjobs.com/challenge-mfg_careers/job/Walker-MI/Financial-Analyst---Rotational_R1617" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.statestreet.com/global/en/job/R-801276"><strong>State Street</strong></a></td>
<td title="Data Engineering &amp; Product, Technology Intern - Full-time Internship (Jan - June 2027)" style="word-break:break-word; overflow-wrap:anywhere;">Data Engineering &amp; Product, Technology Intern...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Quincy<br>Massachusetts<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.statestreet.com/global/en/job/R-801276" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.statestreet.com/global/en/job/R-801241">↳ <strong>State Street</strong></a></td>
<td title="Software Engineering Intern - Full-time Internship (Jan - June 2027)" style="word-break:break-word; overflow-wrap:anywhere;">Software Engineering Intern - Full-time Inter...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Quincy<br>Massachusetts<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.statestreet.com/global/en/job/R-801241" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://mksinst.wd1.myworkdayjobs.com/mkscareersasia/job/China-Wuxi/XMLNAME-2027-Summer-Manufacturing-Engineer-Undergraduate-Intern_R20489"><strong>MKS</strong></a></td>
<td title="2027 Summer Manufacturing Engineer Undergraduate Intern" style="word-break:break-word; overflow-wrap:anywhere;">2027 Summer Manufacturing Engineer Undergradu...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">China Wuxi</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://mksinst.wd1.myworkdayjobs.com/mkscareersasia/job/China-Wuxi/XMLNAME-2027-Summer-Manufacturing-Engineer-Undergraduate-Intern_R20489" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.statestreet.com/global/en/job/R-801274"><strong>State Street</strong></a></td>
<td title="Data Engineering &amp; Product, Technology Intern - Full-time Internship (Jan - June 2027)" style="word-break:break-word; overflow-wrap:anywhere;">Data Engineering &amp; Product, Technology Intern...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Boston<br>Massachusetts<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.statestreet.com/global/en/job/R-801274" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.statestreet.com/global/en/job/R-801269">↳ <strong>State Street</strong></a></td>
<td title="Software Engineering Intern - Full-time Internship (Jan - June 2027)" style="word-break:break-word; overflow-wrap:anywhere;">Software Engineering Intern - Full-time Inter...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Boston<br>Massachusetts<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.statestreet.com/global/en/job/R-801269" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.statestreet.com/global/en/job/R-801273">↳ <strong>State Street</strong></a></td>
<td title="AI Engineering Intern - Full-time Internship (Jan - June 2027)" style="word-break:break-word; overflow-wrap:anywhere;">AI Engineering Intern - Full-time Internship ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Cambridge<br>Massachusetts<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.statestreet.com/global/en/job/R-801273" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.statestreet.com/global/en/job/R-801277">↳ <strong>State Street</strong></a></td>
<td title="Agentic AI Engineering, Technology Intern - Full-time Internship (Jan - June 2027)" style="word-break:break-word; overflow-wrap:anywhere;">Agentic AI Engineering, Technology Intern - F...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Burlington<br>Massachusetts<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.statestreet.com/global/en/job/R-801277" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.statestreet.com/global/en/job/R-801275">↳ <strong>State Street</strong></a></td>
<td title="UX/UI Design Intern - Full-time Internship (Jan - June 2027)" style="word-break:break-word; overflow-wrap:anywhere;">UX/UI Design Intern - Full-time Internship (J...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Burlington<br>Massachusetts<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.statestreet.com/global/en/job/R-801275" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.statestreet.com/global/en/job/R-801284">↳ <strong>State Street</strong></a></td>
<td title="AI Security &amp; Cybersecurity, Technology Intern - Full-time Internship (Jan -June 2027)" style="word-break:break-word; overflow-wrap:anywhere;">AI Security &amp; Cybersecurity, Technology Inter...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Austin<br>Texas<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.statestreet.com/global/en/job/R-801284" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://clarivate.wd3.myworkdayjobs.com/clarivate_careers/job/R155-Belgrade/IP-Admin-Analyst--Entry-level--Trademarks-team-_JREQ137329-2"><strong>Clarivate</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">IP Admin Analyst (Entry level, Trademarks team)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">R155-Belgrade</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://clarivate.wd3.myworkdayjobs.com/clarivate_careers/job/R155-Belgrade/IP-Admin-Analyst--Entry-level--Trademarks-team-_JREQ137329-2" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.merck.com/us/en/job/R431524"><strong>Merck</strong></a></td>
<td title="2027 Future Talent Program - Global Security &amp; Aviation Group Advocacy &amp; Awareness - Intern" style="word-break:break-word; overflow-wrap:anywhere;">2027 Future Talent Program - Global Security ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Rahway<br>New Jersey<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.merck.com/us/en/job/R431524" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://jobs.merck.com/us/en/job/R431528">↳ <strong>Merck</strong></a></td>
<td title="2027 Future Talent Program - Global Security and Enterprise Resilience - Intern" style="word-break:break-word; overflow-wrap:anywhere;">2027 Future Talent Program - Global Security ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Rahway<br>New Jersey<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://jobs.merck.com/us/en/job/R431528" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://cai.wd5.myworkdayjobs.com/computer_aid/job/PA-CLIENT-STATE/Exoskeleton-Design-and-Rehabilitation-Engineering-Intern_R9158"><strong>CAI</strong></a></td>
<td title="Exoskeleton Design and Rehabilitation Engineering Intern" style="word-break:break-word; overflow-wrap:anywhere;">Exoskeleton Design and Rehabilitation Enginee...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">PA-CLIENT-STATE</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://cai.wd5.myworkdayjobs.com/computer_aid/job/PA-CLIENT-STATE/Exoskeleton-Design-and-Rehabilitation-Engineering-Intern_R9158" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.frostbank.com/us/en/job/R262434"><strong>Frost Bank</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">College Intern - Security Analyst</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">San Antonio<br>Texas<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.frostbank.com/us/en/job/R262434" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://fmr.wd1.myworkdayjobs.com/targeted/job/Dublin-Ireland/Technology-Intern_2124825"><strong>Fidelity</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Technology Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Dublin<br>Ireland</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://fmr.wd1.myworkdayjobs.com/targeted/job/Dublin-Ireland/Technology-Intern_2124825" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://symbotic.wd504.myworkdayjobs.com/symbotic/job/USA-Wilmington--MA---HQ/Intern--Machine-Learning-Ops_R8202"><strong>Symbotic</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern - PhD, Physical AI Engineering</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">USA Wilmington<br>MA - HQ</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://symbotic.wd504.myworkdayjobs.com/symbotic/job/USA-Wilmington--MA---HQ/Intern--Machine-Learning-Ops_R8202" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://symbotic.wd504.myworkdayjobs.com/symbotic/job/USA-Remote--Travel/New-Grad--Field-Services-Engineer_R8762">↳ <strong>Symbotic</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">New Grad- Field Services Engineer</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">USA Remote &amp; Travel</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://symbotic.wd504.myworkdayjobs.com/symbotic/job/USA-Remote--Travel/New-Grad--Field-Services-Engineer_R8762" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://chatbot.parsons.com/global/en/job/R189412"><strong>Parsons</strong></a></td>
<td title="Co-op Trainee (Civil Engineering) (Saudi National)" style="word-break:break-word; overflow-wrap:anywhere;">Co-op Trainee (Civil Engineering) (Saudi Nati...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Riyadh<br>Riyadh<br>Saudi Arabia</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://chatbot.parsons.com/global/en/job/R189412" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://godirect.wd5.myworkdayjobs.com/voya_jobs/job/Scottsdale-AZ/IM-Entry-Level-Analyst-Program--Fund-Product-Development-Analyst_JR0033449"><strong>Voya Financial Inc</strong></a></td>
<td title="IM Entry Level Analyst Program: Fund Product Development Analyst" style="word-break:break-word; overflow-wrap:anywhere;">IM Entry Level Analyst Program: Fund Product ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Scottsdale<br>AZ</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://godirect.wd5.myworkdayjobs.com/voya_jobs/job/Scottsdale-AZ/IM-Entry-Level-Analyst-Program--Fund-Product-Development-Analyst_JR0033449" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://chatbot.parsons.com/global/en/job/R189304"><strong>Parsons</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Data Science Intern (Summer 2027)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Huntsville<br>Alabama<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://chatbot.parsons.com/global/en/job/R189304" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://chatbot.parsons.com/global/en/job/R189305">↳ <strong>Parsons</strong></a></td>
<td title="Missile Guidance &amp; Control Systems Intern (Summer 2027)" style="word-break:break-word; overflow-wrap:anywhere;">Missile Guidance &amp; Control Systems Intern (Su...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Huntsville<br>Alabama<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://chatbot.parsons.com/global/en/job/R189305" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.cai.io/us/en/job/R9158"><strong>CAI</strong></a></td>
<td title="Exoskeleton Design and Rehabilitation Engineering Intern" style="word-break:break-word; overflow-wrap:anywhere;">Exoskeleton Design and Rehabilitation Enginee...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.cai.io/us/en/job/R9158" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.autonation.com/us/en/job/JR2026153034"><strong>Autonation</strong></a></td>
<td title="IT Intern - Security Architecture, Engineering and Operations" style="word-break:break-word; overflow-wrap:anywhere;">IT Intern - Security Architecture, Engineerin...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Fort Lauderdale<br>Florida<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.autonation.com/us/en/job/JR2026153034" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.adobe.com/us/en/job/R173610">🔥 <strong>Adobe</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">2027 Intern - Design Research</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">San Jose<br>California<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.adobe.com/us/en/job/R173610" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://sonyglobal.wd1.myworkdayjobs.com/sonyglobalcareers/job/Remote---New-York/Engineering-Intern--AI-Ethics-_JR-119784"><strong>SONY</strong></a></td>
<td title="Research Engineer Intern (Ethical Creative and Protective AI Lab)" style="word-break:break-word; overflow-wrap:anywhere;">Research Engineer Intern (Ethical Creative an...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Remote - New York | Remote - Connecticut | Remote - Michigan | Remote - Florida | Remote - Massachusetts | Remote - New Jersey | Remote - Virginia</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://sonyglobal.wd1.myworkdayjobs.com/sonyglobalcareers/job/Remote---New-York/Engineering-Intern--AI-Ethics-_JR-119784" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.cisco.com/global/en/job/2030901"><strong>Cisco</strong></a></td>
<td title="Product Manager, Campus Switching Management &amp; AgenticOps" style="word-break:break-word; overflow-wrap:anywhere;">Product Manager, Campus Switching Management ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Milpitas<br>California<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.cisco.com/global/en/job/2030901" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.cisco.com/global/en/job/2030131">↳ <strong>Cisco</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Data Engineer I (Intern) - United States</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Triangle Park<br>North Carolina<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.cisco.com/global/en/job/2030131" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://careers.cisco.com/global/en/job/2024111">↳ <strong>Cisco</strong></a></td>
<td title="Software Developer Embedded Systems I (Co-op) - Canada" style="word-break:break-word; overflow-wrap:anywhere;">Software Developer Embedded Systems I (Co-op)...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Kanata<br>Ontario<br>Canada</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://careers.cisco.com/global/en/job/2024111" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://eversource.wd1.myworkdayjobs.com/externalsite/job/Westwood-MA/XMLNAME-2027-Summer--Engineering-Intern--Reliability---Resiliency-Planning_R-032768"><strong>Eversource</strong></a></td>
<td title="2027 Summer: Engineering Intern, Reliability &amp; Resiliency Planning" style="word-break:break-word; overflow-wrap:anywhere;">2027 Summer: Engineering Intern, Reliability ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Westwood<br>MA | Berlin<br>CT</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://eversource.wd1.myworkdayjobs.com/externalsite/job/Westwood-MA/XMLNAME-2027-Summer--Engineering-Intern--Reliability---Resiliency-Planning_R-032768" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://oregonstate.wd501.myworkdayjobs.com/OSU_Careers_Site/job/California/Faculty-Research-Assistant--R5-Amphibian-Field-Coordinator_JR0001991" title="Osu Oregon State University"><strong>Osu Oregon State ...</strong></a></td>
<td title="Faculty Research Assistant: R5 Amphibian Field Coordinator" style="word-break:break-word; overflow-wrap:anywhere;">Faculty Research Assistant: R5 Amphibian Fiel...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">California</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://oregonstate.wd501.myworkdayjobs.com/OSU_Careers_Site/job/California/Faculty-Research-Assistant--R5-Amphibian-Field-Coordinator_JR0001991" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://smithnephew.wd5.myworkdayjobs.com/external/job/Andover-MA/Intern-AI-Engineer-R-D_R92966"><strong>Smith Nephew</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern AI Engineer R&amp;D</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Andover<br>MA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://smithnephew.wd5.myworkdayjobs.com/external/job/Andover-MA/Intern-AI-Engineer-R-D_R92966" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://generac.wd5.myworkdayjobs.com/external/job/Trenton-SC---USA/Operations-Engineering-Intern_JR19046"><strong>Generac</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Summer 2027 - Operations Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Trenton<br>SC - USA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://generac.wd5.myworkdayjobs.com/external/job/Trenton-SC---USA/Operations-Engineering-Intern_JR19046" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://salesforce.wd12.myworkdayjobs.com/slack/job/California---San-Francisco/Summer-2027-Intern---Slack-Research--PhD_JR371622-3">🔥 <strong>Slack</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Summer 2027 Intern - Slack Research, PhD</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">California - San Francisco</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://salesforce.wd12.myworkdayjobs.com/slack/job/California---San-Francisco/Summer-2027-Intern---Slack-Research--PhD_JR371622-3" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://waynefarms.wd1.myworkdayjobs.com/WayneFarms/job/Alabama---Union-Springs-Hatchery/Live-Production-Intern--Hatchery-Study----Summer-2027_2026-70674"><strong>Wayne Farms</strong></a></td>
<td title="Live Production Intern (Egg Pack &amp; Hatchery Study) - Summer 2027" style="word-break:break-word; overflow-wrap:anywhere;">Live Production Intern (Egg Pack &amp; Hatchery S...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Alabama - Union Springs Hatchery</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://waynefarms.wd1.myworkdayjobs.com/WayneFarms/job/Alabama---Union-Springs-Hatchery/Live-Production-Intern--Hatchery-Study----Summer-2027_2026-70674" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://aero.wd5.myworkdayjobs.com/external/job/El-Segundo-CA/XMLNAME-2027-Space-Industry-Market---Business-Analyst-Graduate-Intern_R017491" title="Aerospace Corporation"><strong>Aerospace Corpora...</strong></a></td>
<td title="2027 Space Industry Market &amp; Business Analyst Graduate Intern" style="word-break:break-word; overflow-wrap:anywhere;">2027 Space Industry Market &amp; Business Analyst...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">El Segundo<br>CA | Chantilly<br>VA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://aero.wd5.myworkdayjobs.com/external/job/El-Segundo-CA/XMLNAME-2027-Space-Industry-Market---Business-Analyst-Graduate-Intern_R017491" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://generalmotors.wd5.myworkdayjobs.com/careers_gm/job/Warren-Michigan-United-States-of-America/XMLNAME-2027-Summer-Intern---Research-and-Development---Magnetic-Materials_JR-202621629"><strong>General Motors</strong></a></td>
<td title="2027 Summer Intern - Research and Development - Magnetic Materials" style="word-break:break-word; overflow-wrap:anywhere;">2027 Summer Intern - Research and Development...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Warren<br>Michigan<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://generalmotors.wd5.myworkdayjobs.com/careers_gm/job/Warren-Michigan-United-States-of-America/XMLNAME-2027-Summer-Intern---Research-and-Development---Magnetic-Materials_JR-202621629" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://generalmotors.wd5.myworkdayjobs.com/careers_gm/job/Warren-Michigan-United-States-of-America/XMLNAME-2027-Summer-Intern---Research-and-Development---Defense-Lab-Modeling-and-Simulation_JR-202621729">↳ <strong>General Motors</strong></a></td>
<td title="2027 Summer Intern - Research and Development - Defense Lab Modeling and Simulation" style="word-break:break-word; overflow-wrap:anywhere;">2027 Summer Intern - Research and Development...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Warren<br>Michigan<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://generalmotors.wd5.myworkdayjobs.com/careers_gm/job/Warren-Michigan-United-States-of-America/XMLNAME-2027-Summer-Intern---Research-and-Development---Defense-Lab-Modeling-and-Simulation_JR-202621729" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://generalmotors.wd5.myworkdayjobs.com/careers_gm/job/Warren-Michigan-United-States-of-America/XMLNAME-2027-Summer-Intern---Research-and-Development---Physical-Metallurgist--Steels-_JR-202621636">↳ <strong>General Motors</strong></a></td>
<td title="2027 Summer Intern - Research and Development - Physical Metallurgist (Steels)" style="word-break:break-word; overflow-wrap:anywhere;">2027 Summer Intern - Research and Development...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Warren<br>Michigan<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://generalmotors.wd5.myworkdayjobs.com/careers_gm/job/Warren-Michigan-United-States-of-America/XMLNAME-2027-Summer-Intern---Research-and-Development---Physical-Metallurgist--Steels-_JR-202621636" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://interdigital.wd5.myworkdayjobs.com/InterDigital_Intern/job/Melville-NY/Intern--WIFI---Wireless-Researcher_REQ26-1182" title="Interdigital Interdigital Intern"><strong>Interdigital Inte...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern, WIFI - Wireless Researcher</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Melville<br>NY | CAD_Montreal</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://interdigital.wd5.myworkdayjobs.com/InterDigital_Intern/job/Melville-NY/Intern--WIFI---Wireless-Researcher_REQ26-1182" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://fis.wd5.myworkdayjobs.com/searchjobs/job/US-FL-JAX-347/Intern--MBA-Financial-Analyst--FIS-University-Program_JR0310464"><strong>FIS</strong></a></td>
<td title="Intern, MBA Financial Analyst, FIS University Program" style="word-break:break-word; overflow-wrap:anywhere;">Intern, MBA Financial Analyst, FIS University...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">US FL JAX 347</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://fis.wd5.myworkdayjobs.com/searchjobs/job/US-FL-JAX-347/Intern--MBA-Financial-Analyst--FIS-University-Program_JR0310464" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://gi.wd1.myworkdayjobs.com/global_infrastructure/job/CA--ON--Toronto---25-King-Street-West/Intern---Civil-Engineering-Techology_6725" title="Global Infrastructure"><strong>Global Infrastruc...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern - Civil Engineering Techology</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">CA | ON | Toronto - 25 King Street West</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://gi.wd1.myworkdayjobs.com/global_infrastructure/job/CA--ON--Toronto---25-King-Street-West/Intern---Civil-Engineering-Techology_6725" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://moog.wd5.myworkdayjobs.com/moog_external_career_site/job/Buffalo-NY/Intern--Manufacturing---Industrial-Engineering_R-26-22127"><strong>MOOG</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern, Manufacturing &amp; Industrial Engineering</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Buffalo<br>NY</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://moog.wd5.myworkdayjobs.com/moog_external_career_site/job/Buffalo-NY/Intern--Manufacturing---Industrial-Engineering_R-26-22127" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://abb.wd3.myworkdayjobs.com/External_Career_Page/job/Krakow-Lesser-Poland-Poland/Master-Data-Intern_JR00031651"><strong>ABB</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Master Data Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Krakow<br>Lesser Poland<br>Poland</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://abb.wd3.myworkdayjobs.com/External_Career_Page/job/Krakow-Lesser-Poland-Poland/Master-Data-Intern_JR00031651" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://copart.wd12.myworkdayjobs.com/copart/job/Dallas-TX---Headquarters/AI-Engineer-Intern_JR113247"><strong>Copart</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AI Engineer Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Dallas<br>TX - Headquarters</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://copart.wd12.myworkdayjobs.com/copart/job/Dallas-TX---Headquarters/AI-Engineer-Intern_JR113247" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://takeda.wd502.myworkdayjobs.com/external/job/USA---MA---Hayden---45-55/XMLNAME-2027-Summer-Internship-Program--Quality-Systems---Data-Analytics-Intern_R0193710"><strong>Takeda</strong></a></td>
<td title="2027 Summer Internship Program: Quality Systems &amp; Data Analytics Intern" style="word-break:break-word; overflow-wrap:anywhere;">2027 Summer Internship Program: Quality Syste...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">USA - MA - Hayden - 45-55</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://takeda.wd502.myworkdayjobs.com/external/job/USA---MA---Hayden---45-55/XMLNAME-2027-Summer-Internship-Program--Quality-Systems---Data-Analytics-Intern_R0193710" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://takeda.wd502.myworkdayjobs.com/external/job/USA---MA---Lexington---BIO-OPS/XMLNAME-2027-Summer-Internship-Program--Quality-Systems-Intern_R0193999">↳ <strong>Takeda</strong></a></td>
<td title="2027 Summer Internship Program: Quality Systems Intern" style="word-break:break-word; overflow-wrap:anywhere;">2027 Summer Internship Program: Quality Syste...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">USA - MA - Lexington - BIO OPS</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://takeda.wd502.myworkdayjobs.com/external/job/USA---MA---Lexington---BIO-OPS/XMLNAME-2027-Summer-Internship-Program--Quality-Systems-Intern_R0193999" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://takeda.wd502.myworkdayjobs.com/external/job/Lexington-MA/XMLNAME-2027-Summer-Internship-Program--Process-Data-Engineer-Intern_R0193752">↳ <strong>Takeda</strong></a></td>
<td title="2027 Summer Internship Program: Process Data Engineer Intern" style="word-break:break-word; overflow-wrap:anywhere;">2027 Summer Internship Program: Process Data ...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Lexington<br>MA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://takeda.wd502.myworkdayjobs.com/external/job/Lexington-MA/XMLNAME-2027-Summer-Internship-Program--Process-Data-Engineer-Intern_R0193752" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://takeda.wd502.myworkdayjobs.com/external/job/Lexington-MA/XMLNAME-2027-Summer-Internship-Program--Particle-Characterization-for-Drug-Product-Formulations-Intern_R0193566">↳ <strong>Takeda</strong></a></td>
<td title="2027 Summer Internship Program: Particle Characterization for Drug Product Formulations Intern" style="word-break:break-word; overflow-wrap:anywhere;">2027 Summer Internship Program: Particle Char...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Lexington<br>MA</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://takeda.wd502.myworkdayjobs.com/external/job/Lexington-MA/XMLNAME-2027-Summer-Internship-Program--Particle-Characterization-for-Drug-Product-Formulations-Intern_R0193566" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://takeda.wd502.myworkdayjobs.com/external/job/USA---MA---Lexington---BIO-OPS/XMLNAME-2027-Summer-Internship-Program--Quality-Systems---Knowledge-Management-Intern--Cell-Bank-Center-of-Excellence-_R0193733">↳ <strong>Takeda</strong></a></td>
<td title="2027 Summer Internship Program: Quality Systems &amp; Knowledge Management Intern (Cell Bank Center of Excellence)" style="word-break:break-word; overflow-wrap:anywhere;">2027 Summer Internship Program: Quality Syste...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">USA - MA - Lexington - BIO OPS</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://takeda.wd502.myworkdayjobs.com/external/job/USA---MA---Lexington---BIO-OPS/XMLNAME-2027-Summer-Internship-Program--Quality-Systems---Knowledge-Management-Intern--Cell-Bank-Center-of-Excellence-_R0193733" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://thomsonreuters.wd5.myworkdayjobs.com/external_career_site/job/Switzerland-Zug-Zug/Research-Engineering-Intern_JREQ206552"><strong>Thomson Reuters</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Switzerland<br>Zug<br>Zug</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://thomsonreuters.wd5.myworkdayjobs.com/external_career_site/job/Switzerland-Zug-Zug/Research-Engineering-Intern_JREQ206552" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://thomsonreuters.wd5.myworkdayjobs.com/external_career_site/job/United-Kingdom-London/Research-Engineering-Intern_JREQ206472">↳ <strong>Thomson Reuters</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Research Engineering Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;"><details><summary><strong>4 locations</strong></summary>United Kingdom<br>London | Switzerland<br>Zug<br>Zug</details></td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://thomsonreuters.wd5.myworkdayjobs.com/external_career_site/job/United-Kingdom-London/Research-Engineering-Intern_JREQ206472" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://georgia.wd5.myworkdayjobs.com/TGC/job/82200-PO_000002-822-S-Elbert-Co-Campus/Instructor---Diesel-Equipment-Technology--Elbert-Campus-_JR0000009357" title="Georgia State Government"><strong>Georgia State Gov...</strong></a></td>
<td title="Instructor - Diesel Equipment Technology (Elbert Campus)" style="word-break:break-word; overflow-wrap:anywhere;">Instructor - Diesel Equipment Technology (Elb...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">82200-PO_000002-822 S Elbert Co. Campus</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://georgia.wd5.myworkdayjobs.com/TGC/job/82200-PO_000002-822-S-Elbert-Co-Campus/Instructor---Diesel-Equipment-Technology--Elbert-Campus-_JR0000009357" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://thomsonreuters.wd5.myworkdayjobs.com/external_career_site/job/United-States-of-America-New-York-New-York/Venture-Analyst--Thomson-Reuters-Ventures_JREQ206520"><strong>Thomson Reuters</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Venture Analyst, Thomson Reuters Ventures</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">United States of America<br>New York<br>New York</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://thomsonreuters.wd5.myworkdayjobs.com/external_career_site/job/United-States-of-America-New-York-New-York/Venture-Analyst--Thomson-Reuters-Ventures_JREQ206520" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://gi.wd1.myworkdayjobs.com/global_infrastructure/job/US--MI--Ann-Arbor---206-South-5th-Avenue/Structural-Engineer--Entry-Level--Buildings-_6916" title="Global Infrastructure"><strong>Global Infrastruc...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Structural Engineer, Entry-Level (Buildings)</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">US | MI | Ann Arbor - 206 South 5th Avenue</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://gi.wd1.myworkdayjobs.com/global_infrastructure/job/US--MI--Ann-Arbor---206-South-5th-Avenue/Structural-Engineer--Entry-Level--Buildings-_6916" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://mmc.wd1.myworkdayjobs.com/mmc/job/Kuala-Lumpur---Corporate/Intern---AI-Research-and-Development-Analyst_R_375598"><strong>Marsh</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern - AI Research and Development Analyst</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Kuala Lumpur - Corporate</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://mmc.wd1.myworkdayjobs.com/mmc/job/Kuala-Lumpur---Corporate/Intern---AI-Research-and-Development-Analyst_R_375598" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://brownhealth.wd12.myworkdayjobs.com/External_Careers/job/Rhode-Island-Hospital/Sr-Clinical-Research-Assistant_JR-117511" title="Brown University Health"><strong>Brown University ...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Sr Clinical Research Assistant</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Rhode Island Hospital</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://brownhealth.wd12.myworkdayjobs.com/External_Careers/job/Rhode-Island-Hospital/Sr-Clinical-Research-Assistant_JR-117511" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://brownhealth.wd12.myworkdayjobs.com/External_Careers/job/The-Miriam-Hospital/Sr-Research-Assistant_JR-117491" title="Brown University Health">↳ <strong>Brown University ...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Sr Research Assistant</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">The Miriam Hospital</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://brownhealth.wd12.myworkdayjobs.com/External_Careers/job/The-Miriam-Hospital/Sr-Research-Assistant_JR-117491" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://hpe.wd5.myworkdayjobs.com/jobsathpe/job/Milpitas-California-United-States-of-America/HPE-Labs---Quantum-Computing-Research-Associate-Intern_1218730"><strong>HPE</strong></a></td>
<td title="HPE Labs - Quantum Computing Research Associate Intern" style="word-break:break-word; overflow-wrap:anywhere;">HPE Labs - Quantum Computing Research Associa...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Milpitas<br>California<br>United States of America</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://hpe.wd5.myworkdayjobs.com/jobsathpe/job/Milpitas-California-United-States-of-America/HPE-Labs---Quantum-Computing-Research-Associate-Intern_1218730" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://galileo.wd3.myworkdayjobs.com/galileo_career_site/job/Milano/Intern-IT--School-Service-and-Support_R-30848" title="Galileo Global Education"><strong>Galileo Global Ed...</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Intern IT, School Service and Support</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Milano</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://galileo.wd3.myworkdayjobs.com/galileo_career_site/job/Milano/Intern-IT--School-Service-and-Support_R-30848" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://psu.wd1.myworkdayjobs.com/psu_staff/job/Penn-State-University-Park/Part-Time-Research-Assistant---Health-and-Human-Development_REQ_0000085101-1"><strong>Penn State</strong></a></td>
<td title="Part-Time Research Assistant - Health and Human Development" style="word-break:break-word; overflow-wrap:anywhere;">Part-Time Research Assistant - Health and Hum...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Penn State University Park</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://psu.wd1.myworkdayjobs.com/psu_staff/job/Penn-State-University-Park/Part-Time-Research-Assistant---Health-and-Human-Development_REQ_0000085101-1" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://rockwellautomation.wd1.myworkdayjobs.com/external_rockwell_automation/job/Katowice-Poland/Paid-Embedded-Software--Intern_R26-7772"><strong>Rockwell Automation</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Paid Embedded Software, Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Katowice<br>Poland</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://rockwellautomation.wd1.myworkdayjobs.com/external_rockwell_automation/job/Katowice-Poland/Paid-Embedded-Software--Intern_R26-7772" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">role</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://rockwellautomation.wd1.myworkdayjobs.com/external_rockwell_automation/job/Singapore-Singapore/AI-Agent---System-Test-Automation-Intern_R26-6228">↳ <strong>Rockwell Automation</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">AI Agent &amp; System Test Automation Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Singapore<br>Singapore</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://rockwellautomation.wd1.myworkdayjobs.com/external_rockwell_automation/job/Singapore-Singapore/AI-Agent---System-Test-Automation-Intern_R26-6228" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;">company</td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://marvell.wd1.myworkdayjobs.com/marvellcareers/job/Hsinchu-City/Intern--Product-and-Testing-Engineering--SiPho-and-Optical-Module-_2604619"><strong>Marvell</strong></a></td>
<td title="Product Engineer Intern (SiPho and Optical Module)" style="word-break:break-word; overflow-wrap:anywhere;">Product Engineer Intern (SiPho and Optical Mo...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Hsinchu City</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://marvell.wd1.myworkdayjobs.com/marvellcareers/job/Hsinchu-City/Intern--Product-and-Testing-Engineering--SiPho-and-Optical-Module-_2604619" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://marvell.wd1.myworkdayjobs.com/marvellcareers/job/Taipei/Hardware-Design-Intern_2604260">↳ <strong>Marvell</strong></a></td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Hardware Design Intern</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">Taipei</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://marvell.wd1.myworkdayjobs.com/marvellcareers/job/Taipei/Hardware-Design-Intern_2604260" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
<tr>
<td style="word-break:break-word; overflow-wrap:anywhere;"><a href="https://globalfoundries.wd1.myworkdayjobs.com/external/job/SGP---Woodlands/Advanced-Manufacturing-Engineering-Intern--Jul-Dec-2027-_JR-2603745"><strong>Globalfoundries</strong></a></td>
<td title="Advanced Manufacturing Engineering Intern (Jul-Dec 2027)" style="word-break:break-word; overflow-wrap:anywhere;">Advanced Manufacturing Engineering Intern (Ju...</td>
<td style="word-break:break-word; overflow-wrap:anywhere;">SGP - Woodlands</td>
<td align="center" style="white-space:nowrap; overflow-wrap:anywhere; width:8%;"><a href="https://globalfoundries.wd1.myworkdayjobs.com/external/job/SGP---Woodlands/Advanced-Manufacturing-Engineering-Intern--Jul-Dec-2027-_JR-2603745" style="display:inline-block; max-width:100%;"><img src="https://i.imgur.com/fbjwDvo.png" width="60" alt="Apply" style="display:block; max-width:100%; height:auto; margin:0 auto;"></a></td>
<td style="white-space:nowrap;">2d</td>
<td style="text-align:center; white-space:nowrap;"></td>
</tr>
</tbody>
</table>

[Next page →](https://github.com/KSaifStack/SearchTern-Listings/blob/main/pages/README-2.md)
<!-- searchtern:generation 20261218T100717Z-b087833c4e27 -->
