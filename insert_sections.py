import sys

def main():
    # Read index.html
    with open('index.html', 'r', encoding='utf-8') as f:
        index_content = f.read()
    
    # Extract sections 2 to 6
    start_marker = "<!-- SECTION 2: Premium Services Showcase -->"
    end_marker = "<!-- Global Slate-Green Footer -->"
    
    start_idx = index_content.find(start_marker)
    end_idx = index_content.find(end_marker)
    
    if start_idx == -1 or end_idx == -1:
        print("Markers not found in index.html")
        sys.exit(1)
        
    sections_content = index_content[start_idx:end_idx]
    
    # Read home2.html
    with open('home2.html', 'r', encoding='utf-8') as f:
        home2_content = f.read()
        
    # Find where to insert in home2.html
    home2_end_marker = "<!-- Global Slate-Green Footer -->"
    home2_insert_idx = home2_content.find(home2_end_marker)
    
    if home2_insert_idx == -1:
        print("Marker not found in home2.html")
        sys.exit(1)
        
    # Insert sections
    new_home2_content = home2_content[:home2_insert_idx] + sections_content + home2_content[home2_insert_idx:]
    
    with open('home2.html', 'w', encoding='utf-8') as f:
        f.write(new_home2_content)
        
    print("Successfully inserted sections into home2.html")

if __name__ == "__main__":
    main()
