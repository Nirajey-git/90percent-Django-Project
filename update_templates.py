import os

def update_template_references():
    # Define the directory containing the templates
    templates_dir = '/home/madhu/.src/ninetypercent/website/templates/website'
    
    # List of template files to update
    template_files = [
        'about.html',
        'blog_detail.html',
        'blogs.html',
        'contact.html',
        'home.html',
        'service_detail.html',
        'services.html',
        'partials/blog_sidebar.html'
    ]
    
    # Update each template file
    for template_file in template_files:
        file_path = os.path.join(templates_dir, template_file)
        if os.path.exists(file_path):
            with open(file_path, 'r') as file:
                content = file.read()
            
            # Update template references
            content = content.replace(
                "{% extends 'core/base.html' %}",
                "{% extends 'website/base.html' %}"
            )
            
            # Update include paths
            content = content.replace(
                "{% include 'core/partials/",
                "{% include 'website/partials/"
            )
            
            # Save the updated content
            with open(file_path, 'w') as file:
                file.write(content)
            
            print(f"Updated: {template_file}")
        else:
            print(f"File not found: {template_file}")

if __name__ == "__main__":
    update_template_references()
