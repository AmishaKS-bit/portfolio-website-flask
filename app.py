from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Required for flash messages

# Home route
@app.route('/')
def index():
    return render_template('index.html', title='Home')

# About route
@app.route('/about')
def about():
    skills = ['Python', 'Flask', 'HTML', 'CSS', 'JavaScript', 'Git']
    return render_template('about.html', title='About', skills=skills)

# Projects route
@app.route('/projects')
def projects():
    project_list = [
        {
            'name': 'Headline Scrapping',
            'description': 'News Headlines Web Scraper A simple and powerful Python-based web scraper that collects the latest top news headlines from BBC News and saves them into a text file',
            'technologies': ['Flask', 'HTML', 'CSS'],
            'link': 'https://github.com/AmishaKS-bit/News-Headline-Scraper'
        },
        {
            'name': 'Todo App',
            'description': 'Task management application',
            'technologies': ['Python', 'Flask', 'SQLite'],
            'link': 'https://github.com/AmishaKS-bit/todo_cli_app'
        },
        {
            'name': 'Data Analysis on CSV Files',
            'description': 'Analysis of data from csv files',
            'technologies': ['Python','Pandas''Matplotlib''Jupyter Notebook'],
            'link': 'https://github.com/AmishaKS-bit/Task5_dataanalysis'
        }
    ]
    return render_template('projects.html', title='Projects', projects=project_list)

# Contact route - handles both GET and POST
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # Get form data
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject', 'No Subject')
        message = request.form.get('message')
        
        # Validate form data
        if not name or not email or not message:
            flash('Please fill in all required fields!', 'error')
        else:
            # Here you would typically send an email or save to database
            # For now, we'll just show a success message
            flash(f'Thank you {name}! Your message has been received. I\'ll get back to you soon!', 'success')
            
            # You can log the data or process it
            print(f"Contact Form Submission:")
            print(f"Name: {name}")
            print(f"Email: {email}")
            print(f"Subject: {subject}")
            print(f"Message: {message}")
            
            return redirect(url_for('contact'))
    
    return render_template('contact.html', title='Contact')

# Error handlers
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_server_error(e):
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run(debug=True)