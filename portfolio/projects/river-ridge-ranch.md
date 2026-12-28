---
title: How Do You Define a Tree?
date: 2021-08-06
year: 2021
description: A carbon sequestration report for River Ridge Ranch, built from drone imagery and field data for my master's at Cal State Long Beach.
tags: Remote sensing, UAV, Python
image: images/river-ridge-species-classification.jpg
hero: images/river-ridge-aerial.jpg
hero_alt: Grayscale aerial image from the project, showing scattered trees, a dirt road and open grassland
link: https://storymaps.arcgis.com/stories/ac4b7dfedc614e3ba7e0bd15b2ca6b2c
link_label: View story map
paper: https://doi.org/10.13140/RG.2.2.35334.09289
code: https://github.com/brandonjgeo/ArcGIS-API-for-Python-Raster-Processing
---

River Ridge Ranch is a 722-acre ecological preserve near the southern Sierra Nevada in Tulare County, California. It was used for cattle ranching for over a century and is now recovering from the intense grazing, returning to its natural state as an oak woodland. The River Ridge Institute asked for a study of carbon sequestration on a 53-acre portion of the ranch known as Gary's Swath.

Our question was whether the measurements a carbon sequestration report depends on (tree species, height, diameter at breast height and health) could be collected with an unoccupied aerial vehicle, or UAV, instead of by hand on a steep hillside.

This was my applied research project for the Master of Science in Geographic Information Science at California State University, Long Beach (Cohort 8, summer 2021), written with Kane Diaz and Kevin Bodrogi.

## Collecting the data

We split into two teams. The land team used a real-time kinematic (RTK) GNSS receiver to map each tree's canopy width, area and location, and the ArcGIS Collector app to record species, health, height and diameter at breast height for accuracy reporting.

The UAV team flew an eBee X drone by senseFly with a S.O.D.A. 3D camera to capture RGB nadir and off-nadir imagery for an orthomosaic and a 3D point cloud, and MicaSense RedEdge-M and RedEdge-MX cameras to capture 10-band imagery. The imagery was processed in Pix4Dmapper and ArcGIS Pro.

## Assessing the accuracy of 10-band imagery

By comparing coregistration of manual measurements to computer-generated measurements, I gained key insights into the 10-band imagery dataset created with the MicaSense dual camera system flown on two separate flights over River Ridge Ranch. This analysis helped fine-tune the carbon sequestration report by understanding the overlap of imagery, in order to eliminate any possible errors and anomalies.

The results from this analysis found the shift in pixels is:

- Total RMSE from measurements: about 0.06345 feet
- Total RMSE from software: about 0.067 feet

## Isolating the tree canopy from a 3D point cloud

To create the 3D point cloud, the structure from motion processing method was used to construct a three-dimensional model of the study area at River Ridge Ranch. The model was then classified based on our study criteria, separating the tree canopy from the ground.

<figure>
<img src="../images/river-ridge-point-cloud.jpg" alt="3D point cloud of the hillside, with points classified as ground in dark green and canopy in bright green" loading="lazy">
<figcaption>Tree canopy classified from the 3D point cloud</figcaption>
</figure>

The model was later used to create the canopy height model, which gives the difference between the top of the canopy and the ground surface: in other words, tree height.

<figure>
<img src="../images/river-ridge-canopy-height-model.jpg" alt="3D view of the canopy height model, with taller trees shown in deep purple and the ground in white" loading="lazy">
<figcaption>Canopy height model (CHM)</figcaption>
</figure>

Compared with tree heights measured in the field, the canopy height model showed a 55 percent correlation. We traced most of the difference to the field measurements, which were taken with a clinometer on a steep slope. A regression on those heights predicted diameter at breast height with a 63 percent correlation.

## Mapping species and tree health

A supervised classification of the UAV imagery, trained on our field data, mapped blue oak, live oak and California buckeye across the swath. Checked against the field data with manual oversight, it identified tree species with 79 percent accuracy.

<figure>
<img src="../images/river-ridge-species-classification.jpg" alt="Map of Gary's Swath classified into rock, blue oak, live oak, buckeye, grass, barren ground and shadow" loading="lazy">
<figcaption>Supervised classification by land cover and tree species</figcaption>
</figure>

From the 10-band imagery we made NDVI and NDRE vegetation indices. The NDRE, which reads the canopy of larger trees better, estimated tree health with 87 percent accuracy against our field assessments.

<figure>
<img src="../images/river-ridge-ndvi-ndre.jpg" alt="Side-by-side NDVI and NDRE images of the study area in shades of red" loading="lazy">
<figcaption>NDVI and NDRE</figcaption>
</figure>

## Automating the workflow with Python

I worked in a team to automate processes of the carbon sequestration report using the ArcGIS API for Python. We successfully automated the creation of the canopy height model, the NDVI and NDRE, and the supervised classification, as scripts and toolboxes that later cohorts can adapt for ongoing work at the ranch. The code is on GitHub.

## The carbon sequestration report

With every measurement joined into one dataset, we had biomass parameters for 970 trees at a combined accuracy of 71 percent, and ran the report in i-Tree Eco.

<table class="stack-table">
<caption>Carbon sequestration report for Gary's Swath, by species</caption>
<thead>
<tr><th scope="col">Species</th><th scope="col" class="num">Trees</th><th scope="col" class="num">Carbon stored (tons)</th><th scope="col" class="num">Sequestered (tons/yr)</th><th scope="col" class="num">Sequestered ($/yr)</th><th scope="col" class="num">Structural value ($)</th></tr>
</thead>
<tbody>
<tr><th scope="row">California buckeye</th><td class="num" data-label="Trees">230</td><td class="num" data-label="Carbon stored (tons)">128.23</td><td class="num" data-label="Sequestered (tons/yr)">2.12</td><td class="num" data-label="Sequestered ($/yr)">360.97</td><td class="num" data-label="Structural value ($)">590,049.32</td></tr>
<tr><th scope="row">Blue oak</th><td class="num" data-label="Trees">407</td><td class="num" data-label="Carbon stored (tons)">95.76</td><td class="num" data-label="Sequestered (tons/yr)">3.81</td><td class="num" data-label="Sequestered ($/yr)">649.02</td><td class="num" data-label="Structural value ($)">1,300,961.76</td></tr>
<tr><th scope="row">Live oak</th><td class="num" data-label="Trees">333</td><td class="num" data-label="Carbon stored (tons)">139.80</td><td class="num" data-label="Sequestered (tons/yr)">7.50</td><td class="num" data-label="Sequestered ($/yr)">1,278.64</td><td class="num" data-label="Structural value ($)">1,299,939.83</td></tr>
<tr class="total"><th scope="row">Total</th><td class="num" data-label="Trees">970</td><td class="num" data-label="Carbon stored (tons)">363.79</td><td class="num" data-label="Sequestered (tons/yr)">13.42</td><td class="num" data-label="Sequestered ($/yr)">2,288.63</td><td class="num" data-label="Structural value ($)">3,190,950.91</td></tr>
</tbody>
</table>

Gary's Swath sequesters an estimated 13.42 tons of carbon a year (about $2,290 a year) and stores about 364 tons (about $62,000), with live oak the best overall species for carbon sequestration. Counting structural value, pollution removal and avoided runoff, the trees' environmental benefits come to over $3 million. About half of the area surveyed was grass and herbaceous cover, so the carbon the ranch holds should grow as the oak woodland recovers from decades of grazing.

## What we'd do next

We recommend improving data collection, image analysis and processing, the code, the regression and statistical analyses, and the APIs before applying the method to the whole ranch. A laser range finder for field heights and a LiDAR dataset of the site would both raise the accuracy of the report.
