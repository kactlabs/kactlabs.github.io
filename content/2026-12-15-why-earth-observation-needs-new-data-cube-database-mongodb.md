Title: Why Earth Observation Needs a New Data Cube Database with MongoDB Support
Date: 2026-12-15
Category: SpaceTech
Tags: Open Data Cube, MongoDB, Earth Observation, SAR, STAC, OSGeo, Data Cube, Kactii
Slug: why-earth-observation-needs-new-data-cube-database-mongodb
Status: Published
Cover: image/2026-12-15-why-earth-observation-needs-new-data-cube-database-mongodb/1797377307804-opt.jpg

![1797377307804](image/2026-12-15-why-earth-observation-needs-new-data-cube-database-mongodb/1797377307804-opt.jpg)

Every day, satellites send down more imagery of Earth than any team can look at by hand. Radar satellites see through clouds and darkness. Optical satellites track crops, forests, rivers and cities. The hard part is no longer collecting the data. It is finding the right scenes, lining them up across space and time, and turning them into answers quickly and cheaply.

The software that does this job is called a data cube. The best-known open-source data cube, the Open Data Cube (ODC), has served the community for over a decade. But it was designed for a world of single servers, one database type and one programming language. The world has moved on. We are building a new data cube database that keeps what ODC got right, fixes what holds teams back, and adds first-class MongoDB support so it runs the same way on a laptop and on a cloud cluster.

## The Open Geospatial Stack Is Already Mission-Critical

Open-source geospatial software is not an experiment. It runs inside the world's leading space agencies today.

The Open Source Geospatial Foundation (OSGeo) looks after the core tools of this ecosystem: GDAL for reading raster and vector data, PROJ for map projections, PostGIS for spatial databases, GeoServer and MapServer for serving maps, OpenLayers for web maps, QGIS for desktop analysis, and TorchGeo for deep learning on satellite imagery. Open Data Cube is listed on OSGeo's site as a community project.

**NASA**
NASA's Global Imagery Browse Services (GIBS), which serves the satellite maps behind Worldview, stores its tiles in the Meta Raster Format. JPL wrote that format as a GDAL driver, and it now ships inside standard GDAL.

**ISRO**
ISRO's Bhuvan geoportal, built by NRSC, runs on OpenLayers, GeoServer, GeoWebCache, MapServer and PostgreSQL/PostGIS, with almost the whole stack coming from OSGeo projects.

**Canadian Space Agency**
CSA's official RADARSAT tutorials teach users to work with RADARSAT data in QGIS and in Python with GDAL. GDAL 3.11 added a driver for RADARSAT Constellation Mission products.

The lesson for investors is simple: agencies trust open geospatial infrastructure, and they build on top of it. A better data cube that fits into this ecosystem has a ready audience.

## What Open Data Cube Gets Right

Credit where it is due. ODC began in Australia as the Australian Geoscience Data Cube, a partnership between Geoscience Australia, CSIRO and the National Computational Infrastructure. Its core code repository dates back to March 2015. It has had roughly 100 to 110 contributors and over 8,600 commits, and its institutional partners include NASA through CEOS, USGS and CSIRO.

ODC proved the core idea: index thousands of satellite scenes, then load any area and time range as a single analysis-ready cube in Python. That idea is sound. The way it is built is what has aged.

## Where ODC Holds Teams Back

**Requires a database server**
ODC's own documentation calls its reliance on a direct PostgreSQL connection the key design constraint. Every user who wants to read data needs database credentials, and every deployment needs a PostgreSQL 15+ server to install, secure, back up and upgrade.

**Python only**
ODC's FAQ states that access from R, C++ or other languages is not directly supported. Teams outside Python have to shell out to Python or rebuild the logic themselves.

**Not STAC-native**
ODC uses its own metadata format, EO3. STAC, the SpatioTemporal Asset Catalog, has become the industry standard for describing satellite data, and ODC's docs describe STAC indexing as done in production but not fully integrated.

**Slow, painful upgrades**
Version 1.9.0, released in December 2024, was the first major release in several years. The new spatial driver at first broke companion tools such as Explorer and OWS, and a later version needed database superuser rights to upgrade the schema.

**Index only, no versioning**
ODC catalogues files but does not version them. It offers no transactions, history or rollback for the data itself, and its new driver supports only one storage location per dataset.

**A small active core**
Only about 13 people committed code to ODC's core in the past year. For an organisation betting its operations on a platform, that is a real concentration risk.

Real users feel this. A December 2025 paper by IWMI under CGIAR, on the Limpopo Digital Twin, describes moving away from ODC's legacy cataloguing. They found that users needed database credentials just to read data, that the old pipeline duplicated rasters, and that adding products required developers. They switched their metadata to STAC and noted that STAC is increasingly taking over ODC's cataloguing role.

## Why MongoDB

Satellite metadata is naturally a document: a nested JSON record with a footprint, timestamps, sensor details and links to files. STAC items and ODC's own EO3 records are already JSON. Forcing them into rigid SQL tables is extra work that adds no value. MongoDB stores them as they are.

**Flexible schema**
Radar scenes carry polarisation, orbit direction and look angle. Optical scenes carry cloud cover and sun angle. In MongoDB each sensor keeps its own fields with no schema migrations, which removes one of ODC's biggest operational pains.

**Spherical spatial indexing**
MongoDB's 2dsphere index treats footprints as shapes on a sphere, avoiding the polar distortion of simple latitude/longitude boxes. This matters for Arctic sea ice, polar shipping and climate monitoring, all areas where Canada leads.

**Scale and real-time events**
Sharding spreads the catalogue across machines as archives grow. Change streams let applications react the moment a new scene lands, for example to trigger flood or oil-spill alerts automatically.

**Built-in lineage**
The graph lookup feature can trace which products were derived from which scenes, without a separate graph database.

**Huge developer base**
MongoDB is one of the most widely used databases in the world. Teams can adopt our product with skills they already have.

The key differentiator is that the same query language works in two modes. In server mode it runs on MongoDB. In embedded mode it runs on Jumonji, our own embedded MongoDB-style engine, which needs no server at all. A researcher prototypes on a laptop, and the same code moves to a production cluster unchanged.

| Capability | Open Data Cube | Our New Database |
|---|---|---|
| Catalogue backend | PostgreSQL / PostGIS only | MongoDB (server) or Jumonji (embedded) |
| Runs without a database server | No (test-only in-memory mode) | Yes, embedded mode |
| Metadata standard | EO3, STAC partly integrated | STAC-native |
| Schema changes per sensor | Migrations, admin rights | Flexible documents |
| Storage locations per dataset | One (new driver) | Multiple (cloud, local cache) |
| Data versioning | None | Optional Zarr / Icechunk store |
| SAR-specific queries | Generic | Track, orbit, polarisation, InSAR pairs |
| Lineage | Separate API | Built-in graph lookups |
| Real-time new-scene events | No | Yes, via change streams |

## The Product

**STAC in, cubes out**
Index any STAC catalogue directly, with no conversion step and no copying of rasters, then load any area and time as an xarray cube, just as ODC users expect.

**Versioned cubes**
Cubes that teams build and reuse can be saved to Zarr with Icechunk, an open-source transactional storage engine, giving commits, rollback and reproducible science.

**SAR first**
Synthetic Aperture Radar is the fastest-growing segment of Earth observation and the most poorly served by generic tools. Queries like "all scenes on the same track, 12 days apart, same polarisation" become a single command, ready for change detection and interferometry.

**Knowledge-graph ready**
Lineage and sensor ontology connect to Juuri, our lightweight knowledge-graph library, which links directly to our SAR ontology research.

## An Honest Boundary

We are not trying to replace PostGIS as a spatial analysis engine. MongoDB's spatial operators focus on finding data (intersects, within, near) and work in WGS84 coordinates. Heavy geometry and raster maths will still run in Python with proven OSGeo libraries such as GDAL, shapely and rasterio. We position the product as the fastest way to find, organise and load satellite data, and we let the OSGeo ecosystem do what it already does best. That focus keeps the build achievable and the product sharp.

## Why Now

The market is already moving in our direction, but in pieces. Development Seed is pushing stac-geoparquet to query catalogues without a database server. NASA's ITS_LIVE team built earthcatalog on Parquet and Apache Iceberg for the same reason. Earthmover released Icechunk 2.0 for versioned array storage. ESA chose Zarr for its new Sentinel processing framework. These signals all point the same way: lighter, cloud-native, standards-first infrastructure. Nobody has yet combined them into one product that ODC users can switch to easily, with first-class MongoDB support and native SAR handling. That is the gap we fill.

## Why Kactii

Kactii already builds the components this product needs: Jumonji, an embedded MongoDB-style engine; Juuri, a lightweight knowledge-graph library; and active research on SAR knowledge graphs and ontologies with a US research team. Our K4S (Kactii 4 Space) programme is focused on AI for SpaceTech, and we are pursuing AI partnerships with early-stage Indian SpaceTech startups. We understand the data, the users and the infrastructure.

## What We Are Asking For

We are seeking seed funding to build the minimum viable product over the next development cycle: a STAC-native catalogue with MongoDB and Jumonji backends, an xarray loader compatible with ODC workflows, SAR-aware queries, and one pilot deployment with a SpaceTech or research partner. With that, we will prove that a lighter, MongoDB-ready data cube can do the same job as ODC at lower cost, with less operational effort and better support for radar data.

Earth observation has outgrown its first-generation tools. The next generation should be as easy to start as a notebook and as strong as the agencies that depend on it. We intend to build it.