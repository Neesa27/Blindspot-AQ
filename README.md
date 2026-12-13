# Blindspot-AQ

Where is pollution likely the highest due to density of polluting sources (brick kilns, industry, roads), but no air monitor nearby?

**Live map:** https://neesa27.github.io/Blindspot-AQ/
**Cities:** Kanpur, Lucknow, Varanasi, Prayagraj, Agra

## After the headlines
Year after year, the shocking levels of air pollution in North India find their way to news headlines. It's the same story: children suffer, the elderly succumb and the poor have no escape from the encompassing pollutants in the air. By the time Diwali ends and winter quietly leaves, we've already forgotten about the impending smog ready to capture major cities same time next year. Contradictory to what many believe, the air pollution in India is a year-round problem. According to the World Health Organization, air pollution kills an estimated seven million people worldwide every year.

## Background information
Air pollution originates from various sources, one of which is often overlooked but plays a major role: brick kilns. India is the world's second-largest brick producer with more than a million kilns, with the state of Uttar Pradesh accounting for the highest number. A recent study which mapped brick kilns across India found that 60 per cent of the kilns are located in the Indo-Gangetic Plains, which is the focus of our project. Additionally, many of these kilns are located along riverbanks or in rural areas, with emissions drifting into nearby cities and making kilns a primary source of district-level PM2.5 and black carbon. The brick kiln sector is estimated to contribute 15 per cent of particulate matter and 6 per cent of carbon dioxide emissions, in addition to significant quantities of sulphur and nitrogen pollutants. This is speculated to be due a failure to comply with environmental standards and outdated practices. 

It is also widely agreed upon that pollution is highest on and near major roads. According to the American lung Association, areas near high-traffic roadways often have much higher levels of pollution than the rest of the community and, air pollution from motor vehicles can harm health in a range of ways. For example, nitrogen oxides worsen asthma and increase risk of infection. Additionally, industries are notorious for contributing significantly to air pollution. A study in the International Journal of Health Sciences states that 51% of air pollution in India is caused by industries. 

## The problem
Air monitors are placed in only some locations, so pollution near kilns, roads and industry can go unrecorded. Considering that industries, roads and kilns are mostly located in poorer neighborhoods on the outskirts of cities, pollution disproportionately affects poor communities. Additionally, although a study mapping brick kilns and their affect on pollution (https://www.newindianexpress.com/india/2026/Sep/25/for-the-first-time-brick-kilns-across-india-mapped-to-track-pollution-carbon-emissions
) as well as a map of an interactive map of brick kilns in the NCR region (KilnWatch) exists, nobody has yet combined data for hospitals and schools, and brick kilns, major roads and industries to map where pollution is most likely to exist and most likely to harm people. 

## Who is most at risk
Air pollution harms everyone, but children, older people and people
with existing health problems are among those most at risk.

- **Children:** their airways are more easily irritated, and they
  often breathe through the mouth, which skips the nose's filtering.
  Exposure can impair lung growth.
- **Older people:** they are more likely to already have illnesses
  that pollution can worsen. Higher exposure is linked to more
  hospital admissions and deaths.
- **People with existing health conditions:** those living with
  chronic illness, such as asthma, other lung disease or heart
  disease, face a greater risk of their health getting worse.

**How this project reflects it:** squares with mapped schools and
hospitals score higher, as a rough guide to where children and
patients spend time. The presence of older people and people with 
health issues is estimated by the presence of hospitals.

Sources:
- [WHO: key messages on air pollution and health](https://iris.who.int/server/api/core/bitstreams/3a7708be-3c8b-43d4-a384-0b52444d357f/content)
- [WHO training toolkit: health effects of air pollution](https://cdn.who.int/media/docs/default-source/air-pollution-documents/air-quality-and-health/m3_health-effects-ap.pdf?sfvrsn=c321d085_3&download=true)
- [UK government data cited by UNDRR: groups more affected by outdoor air pollution](https://www.undrr.org/understanding-disaster-risk/terminology/hips/en0103)

## Who it's for
Government pollution control officers who want to decide where to monitor first and resident activists who want to raise their concerns and need a visual aid to do so. 

## How it works
Each roughly 2 km square is scored on nearby pollution sources (brick
kilns, industrial areas, major roads), mapped schools and hospitals,
and distance to the nearest active monitor. The top places get a pin,
and a button drafts an email (with a template) to the regional office.

| File | What it does |
|---|---|
| `config.py` | Lists each city's map boundaries and contact email |
| `fetch.py` | Downloads schools, hospitals, industry and roads from OpenStreetMap, and monitors from OpenAQ |
| `score.py` | Combines that data with the kiln file and scores each square |
| `make_map.py` | Draws the map, adds the contact button, and saves the top places and a draft letter |
| `build_all.py` | Runs the three scripts above for every city and builds the city menu |
| `requirements.txt` | Lists the Python packages to install |
| `.gitignore` | Keeps the API key, data and virtual environment off GitHub |
| `docs/` | Holds the published website |

Order: `build_all.py` reads the city list from `config.py`, then runs
`fetch.py`, `score.py` and `make_map.py` for each city.

### The score
Each square gets a score from 0 to 1:

**score = sources × (0.2 + 0.8 × people) × monitor gap**

| Part | How it is calculated |
|---|---|
| Sources | Equal average of: brick kilns within 2 km (full marks at 5), a major road within 1 km (yes or no), and industrial areas within 2 km (full marks at 3) |
| People | 60% mapped schools (full marks at 5) + 40% mapped hospitals (full marks at 3), within 2 km |
| Monitor gap | Distance to the nearest active monitor, divided by 20 km (maximum 1) |

The 0.2 keeps squares with no mapped school or hospital from
disappearing. A monitor counts as active if it reported in the last
30 days. Darker red means a higher score, and the pins mark up to 10
of the highest-scoring squares, at least 4 km apart.

The weights are our own judgement and have not been validated
against pollution measurements.

## What we aim to fix
- **Monitoring blind spots:** some places near kilns, roads or
  industry may be far from any air monitor.
- **Deciding where to look first:** officials get a ranked list of
  places to check, instead of starting from scratch.
- **Raising concerns:** residents get a pre-filled email to the
  regional pollution control office.

## What could improve if it is used
The map does not reduce pollution by itself. It could help in steps:
better targeted monitoring, then evidence of where the problem is,
then inspections and action.

If that action follows, it could mean:
- **Cleaner air for children** at school and at home
- **Fewer health risks for older people** and those with existing
  illnesses
- **Better conditions for people who work or live near kilns,
  industry and busy roads**, including kiln workers
- **Fairer attention** for areas that current monitoring may miss

## How we would know it worked
- A monitor is placed, even temporarily, at a location we ranked highly
- The readings show whether our ranking was right
- Officials respond to concerns sent through the map

## Data
- Schools, hospitals, roads, industry: OpenStreetMap (ODbL)
- Monitors: OpenAQ
- Brick kilns: APAD (CC BY 4.0)

## Run it
*****It is highly recommended to use the link pasted above to view the program*****
1. `pip install -r requirements.txt`
2. Put a free OpenAQ API key in `key.txt`
3. Save the APAD India coal kiln CSV as `data/kilns.csv`
4. `python build_all.py`

## What already exists
KilnWatch (https://rashmi049-clutch.github.io/kilnwatch/dashboard/) maps brick kilns against schools in Delhi-NCR. Our focus is gaps in monitoring across other cities. Additionally, our program also considers major roads, industries and hospitals when mapping where the pollution affects vulnerable people the most. 

## Limits and future iterations
- This does not measure pollution or exposure.
- The score is our own rule of thumb and has not been validated. This will be corrected to be more accurate in future iterations.
- School data is likely incomplete in the dataset being used. We've counteracted this by also considering regions that don't contain schools from the dataset in our formula. An updated dataset will be used in future iterations. 
- Only coal-fired kilns are included, and some may be out of date. Biomass kilns also produce significant pollution. These will be considered in future iterations as they require heavier data sets. 
- Affects of day-to-day wind is ignored but can be considered in future iterations.
- The emails may not be the most up-to-date as they were taken from government websites.

## Sources 
https://www.newindianexpress.com/india/2026/Sep/25/for-the-first-time-brick-kilns-across-india-mapped-to-track-pollution-carbon-emissions

https://www.lung.org/blog/highway-air-pollution-and-your-health

Sharma, G., Chauhan, A. S., Kumar, S., Gairola, S. U., & Kaur, R. (2022). Analysis of industrial
pollution in India. International Journal of Health Sciences, 6(S5), 2763–2771.
https://doi.org/10.53730/ijhs.v6nS5.9242

https://www.who.int/health-topics/air-pollution#tab=tab_2

https://usa.streetsblog.org/2012/04/24/study-low-income-neighborhoods-much-more-likely-to-have-dangerous-roads

https://www.downtoearth.org.in/health/despite-serious-implications-associated-with-brick-kiln-work-the-issue-remains-largely-overlooked-in-policy-discourse

https://compass.onlinelibrary.wiley.com/doi/10.1111/gec3.12547

https://www.adivasilivesmatter.com/post/brick-kilns-have-a-bad-impact-on-our-environment-personal-account

https://ballardbrief.byu.edu/issue-briefs/the-harmful-effects-of-living-in-brick-kiln-communities-in-the-south-asia-region

https://www.eopugetsound.org/magazine/IS/pollution-disadvantaged-communities

https://news.umich.edu/targeting-minority-low-income-neighborhoods-for-hazardous-waste-sites/

https://iris.who.int/server/api/core/bitstreams/3a7708be-3c8b-43d4-a384-0b52444d357f/content

https://cdn.who.int/media/docs/default-source/air-pollution-documents/air-quality-and-health/m3_health-effects-ap.pdf?sfvrsn=c321d085_3&download=true

https://www.undrr.org/understanding-disaster-risk/terminology/hips/en0103


## AI Usage
Claude was used to debug code and come up with the formula linking number of schools and hospitals to number of brick kilns, major roads and industries in an area to generate a score and a map.
