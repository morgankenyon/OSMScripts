# OSMScripts

I'm kind of a city nerd and I live in Arlington, TX. I've recently been digging into [OpenStreetMap](https://www.openstreetmap.org/#map=5/38.01/-95.84), and here is some data I'm gathering.

> Most scripts are generated with a help from an LLM, usually Gemini or Claude

## Arlington Roads With Missing Lane Attribute

(As of 8/29/2026) 

| | |
| --- | --- |
| Total Network Distance: | 2,600.37 miles| 
| Total Missing Distance: |  1,703.59 miles |
| Network Blindspot (%):|  65.5% of all roads |
| Total Road Segments:    | 29,865 |
| Unmapped Lane Segments:|  20,798|

## Arlington Roads by Lane Count

How many miles of roads Arlington has per lane type.

![arst](./images/arlingtonRoadsByLaneCount_2026_08_29.png)

## Roads with Missing Lane Count

Top 20 road segments (as time of writing).

Rest of the data in [roadsWithMissingLaneCount.csv](/data/roadsWithMissingLaneCount.csv).

|street_name | distance_miles | latitude | longitude | road_type |
|---|---|---|---|---|
|Unnamed Street | 1.1099 mi | 32.669986 | -97.206033 | motorway_link |
|Unnamed Street | 1.0047 mi | 32.675865 | -97.060687 | motorway_link |
|Unnamed Street | 0.9710 mi | 32.676395 | -97.065103 | motorway_link |
|Unnamed Street | 0.8743 mi | 32.759627 | -97.058965 | motorway_link |
|Peyco Drive South / Peyco Drive North   |   0.8174 mi | 32.632823 | -97.139423  | unclassified |
|Peyco Drive South / Peyco Drive North   |   0.8174 mi | 32.632823 | -97.139423  | unclassified |
|Hollow Creek Road    |   0.7941 mi | 32.637104  |-97.164417 |   residential |
|Hollow Creek Road    |   0.7941 mi | 32.637104  |-97.164417 |   residential |
|Commercial Boulevard East / South Commercial Boulevard   |    0.7720 mi | 32.620578 | -97.131068    |   tertiary |
|Commercial Boulevard East / South Commercial Boulevard  |     0.7720 mi | 32.620578 | -97.131068    |   tertiary |
|West Division Street   |    0.7679 mi | 32.731900  |-97.172255   |     primary |
|West Division Street   |    0.7679 mi | 32.731900 | -97.172255   |     primary |
|Unnamed Street   |    0.6891 mi | 32.761749 | -97.064021 | motorway_link |
|East Interstate 30    |   0.6628 mi | 32.760190 | -97.064658   |   secondary |
|Unnamed Street    |   0.6559 mi | 32.759996 | -97.052038 |motorway_link |
|Hidden Oaks Lane / Bateman Way    |   0.6315 mi  |32.661727  |-97.190007  |  residential |
|Hidden Oaks Lane / Bateman Way    |   0.6315 mi  |32.661727 | -97.190007  |  residential |
|Highlander Boulevard   |    0.6224 mi  |32.682204  |-97.108973    |   tertiary |
|Highlander Boulevard   |    0.6224 mi | 32.682204  |-97.108973    |   tertiary |
|Unnamed Street | 0.6190 mi | 32.760644 | -97.060659 | motorway_link |