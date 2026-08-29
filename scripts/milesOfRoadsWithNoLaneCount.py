import osmnx as ox
import pandas as pd

def calculate_total_missing_lanes_length():
    # Enable local caching for fast lookups
    #ox.settings.use_cache = True
    #ox.settings.cache_folder = "./.cache"
    
    print("Checking cache / reading Arlington street network...")
    ox.settings.useful_tags_way = list(set(ox.settings.useful_tags_way + ['lanes']))
    
    try:
        graph = ox.graph_from_place("Arlington, Texas, USA", network_type="drive")
    except Exception as e:
        print(f"Error fetching data: {e}")
        return

    # Convert graph directly to Edges GeoDataFrame
    gdf_edges = ox.graph_to_gdfs(graph, nodes=False, edges=True)
    
    # Total baseline network length
    gdf_edges['length_miles'] = gdf_edges['length'] * 0.000621371
    total_network_miles = gdf_edges['length_miles'].sum()

    # Robust lane cleaner function matching your environment setup
    # Safe function to clean lane counts (immune to lists, numpy arrays, and NaN objects)
    def clean_lanes(val):
        # 1. If it's a list, array, or any collection (except strings), extract the first value
        if hasattr(val, '__iter__') and not isinstance(val, (str, bytes)):
            val = val[0] if len(val) > 0 else 'uncategorized'
            
        # 2. Now check if the single extracted value is missing safely
        if pd.isna(val):
            return 'uncategorized'
            
        # 3. Strip whitespace and convert to a number if valid
        val = str(val).strip()
        if val.isdigit():
            return int(val)
            
        return 'uncategorized'


    gdf_edges['cleaned_lanes'] = gdf_edges['lanes'].apply(clean_lanes) if 'lanes' in gdf_edges.columns else 'uncategorized'
    
    # Filter down strictly to unassigned road segments
    unassigned_roads = gdf_edges[gdf_edges['cleaned_lanes'] == 'uncategorized']
    
    # Calculate sum totals
    missing_miles = unassigned_roads['length_miles'].sum()
    missing_percentage = (missing_miles / total_network_miles) * 100 if total_network_miles > 0 else 0
    missing_segments = len(unassigned_roads)
    total_segments = len(gdf_edges)

    # Output an explicit, scannable summary report
    print("\n==================================================")
    print("      ARLINGTON, TX: MISSING LANE DATA REPORT     ")
    print("==================================================")
    print(f" Total Network Distance:  {total_network_miles:,.2f} miles")
    print(f" Total Missing Distance:   {missing_miles:,.2f} miles")
    print(f" Network Blindspot (%):   {missing_percentage:.1f}% of all roads")
    print("--------------------------------------------------")
    print(f" Total Road Segments:     {total_segments:,}")
    print(f" Unmapped Lane Segments:  {missing_segments:,}")
    print("==================================================")

if __name__ == "__main__":
    calculate_total_missing_lanes_length()
