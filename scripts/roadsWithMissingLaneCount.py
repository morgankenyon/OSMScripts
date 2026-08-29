import osmnx as ox
import pandas as pd

def find_longest_unassigned_lanes():
    # Enable caching for speed
    ox.settings.use_cache = True
    ox.settings.cache_folder = "./.cache"
    
    print("Fetching street network for Arlington, TX... (Checking cache first)")
    ox.settings.useful_tags_way = list(set(ox.settings.useful_tags_way + ['lanes', 'name', 'highway']))
    
    try:
        graph = ox.graph_from_place("Arlington, Texas, USA", network_type="drive")
    except Exception as e:
        print(f"Error fetching data: {e}")
        return

    # Convert graph directly to Edges GeoDataFrame
    gdf_edges = ox.graph_to_gdfs(graph, nodes=False, edges=True)
    
    # 1. Clean the lane data using our proven unpacking logic
    def clean_lanes(val):
        if isinstance(val, list):
            val = val[0] if len(val) > 0 else 'uncategorized'
        if pd.isna(val):
            return 'uncategorized'
        val = str(val).strip()
        if val.isdigit():
            return int(val)
        return 'uncategorized'

    gdf_edges['cleaned_lanes'] = gdf_edges['lanes'].apply(clean_lanes) if 'lanes' in gdf_edges.columns else 'uncategorized'
    
    # 2. Filter down strictly to roads that DO NOT have a lane count
    unassigned_roads = gdf_edges[gdf_edges['cleaned_lanes'] == 'uncategorized'].copy()
    
    if unassigned_roads.empty:
        print("No roads without lane counts were found in Arlington!")
        return

    # 3. Clean up the Name and Highway tags (unpacking lists if OSM returned multiple values)
    # Safe function to clean text tags (handles lists, single strings, and NaN values)
    def clean_text_tags(val):
        # 1. Check if it's a list first to avoid the Pandas array error
        if isinstance(val, list):
            return " / ".join([str(v) for v in val if pd.notna(v)])
            
        # 2. If it's a single value, check if it's blank/NaN safely
        if pd.isna(val):
            return "Unnamed Street"
            
        return str(val)


    unassigned_roads['street_name'] = unassigned_roads['name'].apply(clean_text_tags) if 'name' in unassigned_roads.columns else "Unnamed Street"
    unassigned_roads['road_type'] = unassigned_roads['highway'].apply(clean_text_tags) if 'highway' in unassigned_roads.columns else "uncategorized"
    
    # Convert native length (meters) to miles
    unassigned_roads['distance_miles'] = unassigned_roads['length'] * 0.000621371
    
    # 4. Extract geographic coordinates (Centroid of the road segment line)
    # Using centroid ensures we get a single Lat/Long pair right in the middle of the segment
    centroids = unassigned_roads.geometry.centroid
    unassigned_roads['latitude'] = centroids.y
    unassigned_roads['longitude'] = centroids.x

    # 5. Compile and format the final list
    final_list = unassigned_roads[[
        'street_name', 
        'distance_miles', 
        'latitude', 
        'longitude', 
        'road_type'
    ]].copy()
    
    # Sort in descending order (longest segment on top)
    final_list = final_list.sort_values(by='distance_miles', ascending=False)
    
    # Display the top 20 longest segments to the console
    print("\n=== Longest Road Stretches in Arlington Missing Lane Data ===")
    print(final_list.head(20).to_string(index=False, formatters={
        'distance_miles': '{:,.4f} mi'.format,
        'latitude': '{:.6f}'.format,
        'longitude': '{:.6f}'.format
    }))
    
    # Export the entire list to a CSV file for deep analysis
    final_list.to_csv("arlington_missing_lanes_report.csv", index=False)
    print("\nFull report successfully compiled and saved to 'arlington_missing_lanes_report.csv'")

if __name__ == "__main__":
    find_longest_unassigned_lanes()
