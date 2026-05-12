from flask import Flask, render_template, request, redirect, session, Response, url_for
from database.db_config import get_db_connection
from dotenv import load_dotenv
import bcrypt
import os

load_dotenv()

app = Flask(__name__)

app.secret_key = os.getenv("SECRET_KEY")

# Home Page
@app.route('/')
def home():

    try:
        connection = get_db_connection()

        if connection is None:
            return "Database connection failed"

        cursor = connection.cursor()

        cursor.execute("SELECT DATABASE();")

        result = cursor.fetchone()

        cursor.close()
        connection.close()

        db_name = result[0]

        return render_template(
            'index.html',
            database_status=f"Connected to Database: {db_name}"
        )

    except Exception as e:
        print(e)
        return "Database connection failed"


# Signup Page
@app.route('/signup', methods=['GET', 'POST'])
def signup():

    if request.method == 'POST':

        full_name = request.form['full_name']
        email = request.form['email']
        password = request.form['password']
        hashed_password = bcrypt.hashpw(
            password.encode('utf-8'),
            bcrypt.gensalt()
        )

        try:
            connection = get_db_connection()

            if connection is None:
                return "Database connection failed"

            cursor = connection.cursor()

            check_query = "SELECT * FROM users WHERE email = %s"

            cursor.execute(check_query, (email,))

            existing_user = cursor.fetchone()

            if existing_user:

                cursor.close()
                connection.close()

                return render_template(

                    'signup.html',

                    error="Email already registered"

                )

            query = """
                INSERT INTO users(full_name, email, password)
                VALUES(%s, %s, %s)
            """

            values = (full_name, email, hashed_password)

            cursor.execute(query, values)

            connection.commit()

            cursor.close()
            connection.close()

            return redirect(url_for('login'))

        except Exception as e:
            return f"Error: {str(e)}"

    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        try:

            connection = get_db_connection()

            if connection is None:
                return "Database connection failed"

            cursor = connection.cursor()

            query = "SELECT * FROM users WHERE email = %s"

            cursor.execute(query, (email,))

            user = cursor.fetchone()

            cursor.close()
            connection.close()

            if user:

                stored_password = user[3]

                # Convert string password to bytes if needed
                if isinstance(stored_password, str):
                    stored_password = stored_password.encode('utf-8')

                if bcrypt.checkpw(
                    password.encode('utf-8'),
                    stored_password
                ):

                    session['user_id'] = user[0]
                    session['user_name'] = user[1]

                    return redirect('/dashboard')

                else:

                    return render_template(
                        'login.html',
                        error="Invalid Password"
                    )

            else:

                return render_template(
                    'login.html',
                    error="User Not Found"
                )

        except Exception as e:

            return f"Error: {str(e)}"

    return render_template('login.html')

@app.route('/dashboard')
def dashboard():

    if 'user_id' in session:

        company = request.args.get('company')
        industry = request.args.get('industry')
        country = request.args.get('country')

        try:

            connection = get_db_connection()

            if connection is None:
                return "Database connection failed"

            cursor = connection.cursor()

            # Total Layoffs

            cursor.execute("""

                SELECT SUM(total_laid_off)

                FROM layoffs_data

            """)

            total_layoffs = cursor.fetchone()[0] or 0

            # Total Companies

            cursor.execute("""

                SELECT COUNT(DISTINCT company)

                FROM layoffs_data

            """)

            total_companies = cursor.fetchone()[0]

            # Total Industries

            cursor.execute("""

                SELECT COUNT(DISTINCT industry)

                FROM layoffs_data

            """)

            total_industries = cursor.fetchone()[0]

            # Total Countries

            cursor.execute("""

                SELECT COUNT(DISTINCT country)

                FROM layoffs_data

            """)

            total_countries = cursor.fetchone()[0]

            # Industries List

            cursor.execute("""

                SELECT DISTINCT industry

                FROM layoffs_data

                ORDER BY industry ASC

            """)

            industries = cursor.fetchall()

            # Countries List

            cursor.execute("""

                SELECT DISTINCT country

                FROM layoffs_data

                ORDER BY country ASC

            """)

            countries = cursor.fetchall()

            # Industry Analytics

            cursor.execute("""

                SELECT industry, SUM(total_laid_off)

                FROM layoffs_data

                GROUP BY industry

                ORDER BY SUM(total_laid_off) DESC
                           
                Limit 10           

            """)
            
            industry_data = cursor.fetchall()

            industry_labels = []

            industry_layoffs = []

            other_data = None

            for row in industry_data:

                industry_name = str(row[0] or "Unknown")

                layoff_count = int(row[1] or 0)

                if industry_name.lower() == "other":

                    other_data = (industry_name, layoff_count)

                else:

                    industry_labels.append(industry_name)

                    industry_layoffs.append(layoff_count)

            # Add "Other" at the end

            if other_data:

                industry_labels.append(other_data[0])

                industry_layoffs.append(other_data[1])

            # Year Wise Analytics

            cursor.execute("""

                SELECT 
                YEAR(STR_TO_DATE(layoff_date, '%d-%m-%Y')),
                SUM(total_laid_off)

                FROM layoffs_data

                GROUP BY YEAR(STR_TO_DATE(layoff_date, '%d-%m-%Y'))

                ORDER BY YEAR(STR_TO_DATE(layoff_date, '%d-%m-%Y'))

            """)

            year_data = cursor.fetchall()

            year_labels = []

            year_layoffs = []

            for row in year_data:

                year_labels.append(str(row[0]))

                year_layoffs.append(row[1] or 0)

            # Chart Data

            cursor.execute("""

                SELECT company, SUM(total_laid_off)

                FROM layoffs_data

                GROUP BY company

                ORDER BY SUM(total_laid_off) DESC

                LIMIT 10

            """)

            chart_data = cursor.fetchall()

            companies = []

            layoffs = []

            for row in chart_data:

                companies.append(str(row[0] or "Unknown"))

                layoffs.append(int(row[1] or 0))

            # Top Companies Analytics

            query = """

                SELECT company, SUM(total_laid_off)

                FROM layoffs_data

                WHERE 1=1

            """

            params = []

            if company and company.strip():

                query += " AND company LIKE %s"

                params.append('%' + company + '%')

            if industry and industry.strip():

                query += " AND industry = %s"

                params.append(industry)

            if country and country.strip():

                query += " AND country = %s"

                params.append(country)

            query += """

                GROUP BY company

                ORDER BY SUM(total_laid_off) DESC

                LIMIT 10

            """

            cursor.execute(query, tuple(params))

            top_companies = cursor.fetchall()

            cursor.close()

            connection.close()

            return render_template(

                'dashboard.html',

                user_name=session['user_name'],

                total_layoffs=total_layoffs,

                total_companies=total_companies,

                total_industries=total_industries,

                total_countries=total_countries,

                companies=companies,

                layoffs=layoffs,

                top_companies=top_companies,

                industries=industries,

                countries=countries,

                industry_labels=industry_labels,

                industry_layoffs=industry_layoffs,

                year_labels=year_labels,

                year_layoffs=year_layoffs
            )

        except Exception as e:

            return f"Dashboard Error: {str(e)}"

    return redirect(url_for('login'))

@app.route('/logout')
def logout():

    session.clear()

    return redirect('/signup')

@app.route('/reports')
def reports():

    if 'user_id' in session:

        try:

            connection = get_db_connection()

            if connection is None:
                return "Database connection failed"

            cursor = connection.cursor()

            # Total Layoffs
            cursor.execute("""

                SELECT SUM(total_laid_off)

                FROM layoffs_data

            """)

            total_layoffs = cursor.fetchone()[0] or 0

            # Total Companies
            cursor.execute("""

                SELECT COUNT(DISTINCT company)

                FROM layoffs_data

            """)

            total_companies = cursor.fetchone()[0] or 0

            # Most Affected Industry
            cursor.execute("""

                SELECT industry, SUM(total_laid_off)

                FROM layoffs_data

                GROUP BY industry

                ORDER BY SUM(total_laid_off) DESC

                LIMIT 1

            """)

            top_industry = cursor.fetchone()

            # Most Affected Country
            cursor.execute("""

                SELECT country, SUM(total_laid_off)

                FROM layoffs_data

                GROUP BY country

                ORDER BY SUM(total_laid_off) DESC

                LIMIT 1

            """)

            top_country = cursor.fetchone()

            # Top Companies Report
            cursor.execute("""

                SELECT company, SUM(total_laid_off)

                FROM layoffs_data

                GROUP BY company

                ORDER BY SUM(total_laid_off) DESC

                LIMIT 10

            """)

            top_companies = cursor.fetchall()

            cursor.close()

            connection.close()

            return render_template(

                'reports.html',

                total_layoffs=total_layoffs,

                total_companies=total_companies,

                top_industry=top_industry,

                top_country=top_country,

                top_companies=top_companies

            )

        except Exception as e:

            return f"Reports Error: {str(e)}"

    return redirect(url_for('login'))

@app.route('/download-report')
def download_report():

    if 'user_id' not in session:

        return redirect(url_for('login'))

    connection = get_db_connection()

    if connection is None:
        return "Database connection failed"

    cursor = connection.cursor()

    cursor.execute("""

        SELECT company, SUM(total_laid_off)

        FROM layoffs_data

        GROUP BY company

        ORDER BY SUM(total_laid_off) DESC

        LIMIT 10

    """)

    data = cursor.fetchall()

    cursor.close()

    connection.close()

    def generate():

        output = []

        header = ['Company', 'Total Layoffs']

        output.append(','.join(header))

        for row in data:

            output.append(f"{row[0]},{row[1]}")

        return '\n'.join(output)

    return Response(

        generate(),

        mimetype='text/csv',

        headers={

            "Content-Disposition":

            "attachment; filename=top_companies_report.csv"

        }

    )

@app.route('/job-market')
def job_market():

    if 'user_id' in session:

        connection = get_db_connection()

        if connection is None:
            return "Database connection failed"

        cursor = connection.cursor()

        # Most Affected Industry

        cursor.execute("""

            SELECT industry, SUM(total_laid_off)

            FROM layoffs_data

            GROUP BY industry

            ORDER BY SUM(total_laid_off) DESC

            LIMIT 1

        """)

        top_industry = cursor.fetchone()

        # Least Affected Industry

        cursor.execute("""

            SELECT industry, SUM(total_laid_off)

            FROM layoffs_data

            GROUP BY industry

            ORDER BY SUM(total_laid_off) ASC

            LIMIT 1

        """)

        least_industry = cursor.fetchone()

        # Highest Layoff Year

        cursor.execute("""

            SELECT YEAR(STR_TO_DATE(layoff_date, '%d-%m-%Y')),

            SUM(total_laid_off)

            FROM layoffs_data

            GROUP BY YEAR(STR_TO_DATE(layoff_date, '%d-%m-%Y'))

            ORDER BY SUM(total_laid_off) DESC

            LIMIT 1

        """)

        highest_year = cursor.fetchone()

        # Total Countries

        cursor.execute("""

            SELECT COUNT(DISTINCT country)

            FROM layoffs_data

        """)

        total_countries = cursor.fetchone()[0]

        cursor.close()

        connection.close()

        return render_template(

            'job_market.html',

            top_industry=top_industry,

            least_industry=least_industry,

            highest_year=highest_year,

            total_countries=total_countries

        )

    return redirect(url_for('login'))

@app.route('/layoff-analytics')
def layoff_analytics():

    if 'user_id' not in session:

        return redirect(url_for('login'))

    connection = get_db_connection()

    if connection is None:
        return "Database connection failed"

    cursor = connection.cursor()

    # Total Layoffs

    cursor.execute("""

        SELECT SUM(total_laid_off)

        FROM layoffs_data

    """)

    total_layoffs = cursor.fetchone()[0] or 0

    # Top Industry

    cursor.execute("""

        SELECT industry, SUM(total_laid_off)

        FROM layoffs_data

        GROUP BY industry

        ORDER BY SUM(total_laid_off) DESC

        LIMIT 1

    """)

    top_industry = cursor.fetchone()

    # Top Country

    cursor.execute("""

        SELECT country, SUM(total_laid_off)

        FROM layoffs_data

        GROUP BY country

        ORDER BY SUM(total_laid_off) DESC

        LIMIT 1

    """)

    top_country = cursor.fetchone()

    # Highest Layoff Year

    cursor.execute("""

        SELECT YEAR(STR_TO_DATE(layoff_date, '%d-%m-%Y')),

        SUM(total_laid_off)

        FROM layoffs_data

        GROUP BY YEAR(STR_TO_DATE(layoff_date, '%d-%m-%Y'))

        ORDER BY SUM(total_laid_off) DESC

        LIMIT 1

    """)

    highest_year = cursor.fetchone()

    # Top Companies

    cursor.execute("""

        SELECT company, SUM(total_laid_off)

        FROM layoffs_data

        GROUP BY company

        ORDER BY SUM(total_laid_off) DESC

        LIMIT 10

    """)

    top_companies = cursor.fetchall()

    # Year Wise Layoffs

    cursor.execute("""

        SELECT YEAR(STR_TO_DATE(layoff_date, '%d-%m-%Y')),

        SUM(total_laid_off)

        FROM layoffs_data

        GROUP BY YEAR(STR_TO_DATE(layoff_date, '%d-%m-%Y'))

        ORDER BY YEAR(STR_TO_DATE(layoff_date, '%d-%m-%Y'))

    """)

    year_data = cursor.fetchall()

    year_labels = [str(row[0]) for row in year_data]

    year_layoffs = [row[1] for row in year_data]

    # Industry Wise Layoffs

    cursor.execute("""

        SELECT industry, SUM(total_laid_off)

        FROM layoffs_data

        GROUP BY industry

        ORDER BY SUM(total_laid_off) DESC

        LIMIT 6

    """)

    industry_data = cursor.fetchall()

    industry_labels = []

    industry_layoffs = []

    other_data = None

    for row in industry_data:

        industry_name = row[0]
        layoff_count = row[1]

        if industry_name.lower() == "other":

            other_data = (industry_name, layoff_count)

        else:

            industry_labels.append(industry_name)
            industry_layoffs.append(layoff_count)

    # Add "Other" at the end

    if other_data:

        industry_labels.append(other_data[0])
        industry_layoffs.append(other_data[1])

    cursor.close()

    connection.close()

    return render_template(

        'layoff_analytics.html',

        total_layoffs=total_layoffs,

        top_industry=top_industry,

        top_country=top_country,

        highest_year=highest_year,

        top_companies=top_companies,

        year_labels=year_labels,

        year_layoffs=year_layoffs,

        industry_labels=industry_labels,

        industry_layoffs=industry_layoffs

    )

if __name__ == '__main__':

    app.run()