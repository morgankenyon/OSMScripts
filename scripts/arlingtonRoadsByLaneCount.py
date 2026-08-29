import osmnx as ox
import pandas as pd
import matplotlib.pyplot as plt

def analyze_arlington_lanes():
    # Enable local caching to speed up subsequent runs
    ox.settings.use_cache = True
    ox.settings.cache_folder = "./.cache"
    
    print("Checking cache / fetching street network for Arlington, TX...")
    ox.settings.useful_tags_way = list(set(ox.settings.useful_tags_way + ['lanes']))
    
    try:
        graph = ox.graph_from_place("Arlington, Texas, USA", network_type="drive")
    except Exception as e:
        print(f"Error fetching data: {e}")
        return None

    # Convert graph directly to Edges GeoDataFrame
    gdf_edges = ox.graph_to_gdfs(graph, nodes=False, edges=True)
    
    if 'lanes' not in gdf_edges.columns:
        gdf_edges['lanes'] = 'uncategorized'

    # Safe function to extract and clean lane counts
    def clean_lanes(val):
        if isinstance(val, list):
            val = val[0] if len(val) > 0 else 'uncategorized'
        if pd.isna(val):
            return 'uncategorized'
        val = str(val).strip()
        if val.isdigit():
            return int(val)
        return 'uncategorized'

    # Process and convert length metrics to miles
    gdf_edges['lanes'] = gdf_edges['lanes'].apply(clean_lanes)
    gdf_edges['length_miles'] = gdf_edges['length'] * 0.000621371
    
    # Aggregate strictly by lane count
    breakdown = gdf_edges.groupby('lanes').agg(
        segment_count=('length', 'count'),
        total_miles=('length_miles', 'sum')
    ).reset_index()
    
    # Sort logically: Numbers first, uncategorized last
    breakdown['sort_key'] = breakdown['lanes'].apply(lambda x: x if isinstance(x, int) else 999)
    breakdown = breakdown.sort_values(by='sort_key').drop(columns=['sort_key'])

    print("\n=== Arlington, TX Lane Distribution ===")
    print(breakdown.to_string(index=False, formatters={
        'total_miles': '{:,.2f}'.format,
        'segment_count': '{:,}'.format
    }))
    
    return breakdown

def plot_lane_histogram(breakdown):
    if breakdown is None or breakdown.empty:
        return

    print("\nGenerating lane distribution histogram...")
    
    # Prepare labels converting integers to strings for layout consistency
    x_labels = [f"{x} Lanes" if isinstance(x, int) else str(x).title() for x in breakdown['lanes']]
    y_values = breakdown['total_miles'].values

    plt.figure(figsize=(10, 6))
    bars = plt.bar(x_labels, y_values, color='teal', edgecolor='black', alpha=0.85)
    
    # Add exact mileage text values over the top of each bar
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2.0, height + (max(y_values) * 0.01),
                 f'{height:,.1f} mi', 
                 ha='center', va='bottom', fontsize=9, fontweight='bold')

    # Styling elements
    plt.title('Arlington, TX: Street Network Breakdown by Number of Lanes', fontsize=13, fontweight='bold', pad=15)
    plt.xlabel('Lane Configuration', fontsize=11, labelpad=10)
    plt.ylabel('Total Distance (Miles)', fontsize=11, labelpad=10)
    
    # Remove top and right boundary lines
    plt.gca().spines['top'].set_visible(False)
    plt.gca().spines['right'].set_visible(False)
    
    plt.grid(axis='y', linestyle='--', alpha=0.3)
    plt.tight_layout()
    
    # Save the output image
    plt.savefig('arlington_lane_distribution.png', dpi=300)
    print("Histogram successfully saved as 'arlington_lane_distribution.png'")
    plt.show()

if __name__ == "__main__":
    lane_data = analyze_arlington_lanes()
    plot_lane_histogram(lane_data)
