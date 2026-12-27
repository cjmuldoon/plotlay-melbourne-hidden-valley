# Melbourne's hidden valley

Take the buildings away and Melbourne's city centre is a valley, with Elizabeth Street along its floor. Along Bourke Street the ground drops about 17 metres to Elizabeth Street, then climbs about 25 metres to Spring Street. Made with [Plotlay](https://www.getplotlay.com): the showcase page, with a film, is [getplotlay.com/showcase/melbourne-hidden-valley](https://www.getplotlay.com/showcase/melbourne-hidden-valley/), and the point cloud opens in the app at [app.plotlay.io/?example=melbourne-hidden-valley](https://app.plotlay.io/?example=melbourne-hidden-valley&pointspace=ps_melbourne2018).

![Streams of rain on the bare ground of central Melbourne, joining along Elizabeth Street](visuals/rain.jpg)

## Along Bourke Street

| Place | Metres east of Elizabeth Street | Height above sea level |
|---|---|---|
| Crest, between William and Queen Streets | -360 | 24.9 m |
| Lowest, just east of Elizabeth Street | 20 | 8.2 m |
| Spring Street | 920 | 33.5 m |

## Method

1. **Points**: 28 of the 215 tiles of the City of Melbourne's 2018 point cloud, made from aerial photos.
2. **Street height**: every 20 m along Bourke Street, the points within 8 m of its line, and the height a tenth of them lie below. That is the road surface under trams, awnings and trees.
3. **Rain**: in Plotlay, drops run down Geoscience Australia's 5 m model of the bare ground, each to the lowest place next to it.

## Check it

Download the point cloud (4.3 GB) from the City of Melbourne, unpack the tiles, then:

```
pip install numpy
python3 python/check.py FOLDER_OF_LAS_TILES
```

It reads the council's tiles without Plotlay. Its heights are within 0.07 m of the table at all 72 places (`data/python_check.txt`).

## Read it carefully

- **The rain shows the slope of today's ground.** It leaves out drains, kerbs and buildings, so it is no flood forecast.
- **The 1972 water may have taken other paths.** On 17 February 1972 more than 75 mm of rain fell in about an hour, and the water in Elizabeth Street was up to 1.5 metres deep, [Melbourne Water says](https://letstalk.melbournewater.com.au/flood-information/community-stories/1972-elizabeth-street-transformed).
- **The points are from 2018.** Two deep hollows in the pictures are open to the sky in the points. They look like building sites.

## In this repository

- `data/bourke-street-heights.csv`: the height every 20 m.
- `python/check.py`: works the heights out again from the council's tiles.
- `powerbi/README.md`: how to chart the table in Power BI.
- `visuals/`: the pictures and the report, made in Plotlay.

## Sources and licences

- [City of Melbourne 3D Point Cloud 2018](https://data.melbourne.vic.gov.au/explore/dataset/city-of-melbourne-3d-point-cloud-2018/), CC BY 4.0. The tiles are not copied here.
- Ground: © Commonwealth of Australia (Geoscience Australia) 5 m LiDAR DEM, CC BY 4.0, and other open terrain models, via [Mapterhorn](https://mapterhorn.com/attribution).
- Street names: © OpenStreetMap contributors, [Open Database Licence](https://www.openstreetmap.org/copyright).

The data is under CC BY 4.0 ([LICENSE-DATA](LICENSE-DATA)), the visuals are CC BY 4.0 and the code is MIT ([LICENSE](LICENSE)). Details in [NOTICE](NOTICE).

This is Wurundjeri Woi Wurrung Country. We pay our respects to Wurundjeri Woi Wurrung Elders past and present.
