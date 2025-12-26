from openai import OpenAI
from dotenv import load_dotenv
import json
import os

load_dotenv()  

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


from openai import OpenAI
import json

client = OpenAI(api_key="")

def match_company(user_query: str, search_results: dict):
    """
    Select the correct company from search results and extract key fields.
    """

    system_prompt = """
    You are a company-matching engine.
    Your job:
    1. Determine which search result best matches the user's intended company.
    2. Use name similarity, industry relevance, location, and snippet content.
    3. If none of the results appear to reference the user's intended company,
       return:
       {
         "matched_company": null,
         "reason": "No strong match found."
       }
    4. Extract the following fields ONLY from the provided search results:
       - title
       - link
       - industry (if it is not in the search results, return "-")
       - company_size (only number range for example "10-20", no units, if it is not in the search results, return "-")
       - headquarters (if it is not in the search results, return "-")
    5. If a field is missing in the snippet, return "unknown".
    6. Output only valid JSON.
    """

    user_prompt = f"""
    User searched for: "{user_query}"

    Here are the search results (JSON):
    {json.dumps(search_results)}
    """
    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        )
         
        data = json.loads(response.choices[0].message.content)
        return data
    except Exception as e:
        print(f"Error in match_company: {e}")
    

def city_in_country(city, countries):
    prompt = f"""
    Answer only true or false.
    Is the city "{city}" located in these countries "{countries}"?
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    
    answer = response.choices[0].message.content.strip().lower()
    return answer == "true"


all_job_levels = {
            'Lower Managment (Employee)': ['Intern', 'Analyst', 'Specialist', 'Consultant', 'Planner', 'Agent', 'Associate', 'Auditor', 'Defender', 'Buyer', 'Scientist', 'Operator', 'Coordinator', 'Accountant', 'Representative', 'Recruiter', 'Designer', 'Inspector', 'MD (Medical Doctor)', 'Officer', 'Secretary', 'Developer', 'Strategist', 'Expert', 'Technician', 'Writer', 'Professor', 'Programmer', 'Operator', 'Producer', 'Administrator', 'Admin', 'Engineer'],
            'Senior Lower Managment (Sr Employee)': ['Supervisor', 'Chief', 'Senior', 'Lead', 'Principal'],
            'Middle Managment (Manager)': ['Lead', 'Leader', 'Team Lead','Manager', 'Chief', "Mgr", "Mngr",'Architect','Product Owner', 'Applications Owner', 'Business Owner'],
            'Senior Middle Management (Sr Manager)': ['Senior Manager', 'Senior Team Leader', 'Senior Team Lead', 'Sr mngr', 'Sr manager', 'Srmngr', 'Srmanager', 'Assistant Director','Associate Director', 'Executive', 'Senior Executive'],
            'Senior Management (Director)': ['Director', 'Head', 'Principal', 'General manager', 'Executive Director', 'Managing Director', 'Executive', 'Controller', 'Comptroller', 'Treasurer', 'Counsel', 'Deputy Director', 'Senior Director', 'Sr dir', 'Srdir', 'Srdirector', 'Sr director', 'Associate Vice President', 'Assistant Vice President', 'AVP', 'Vice President', 'VP', 'Senior Vice President', 'SVP', 'Executive Vice President', 'EVP', 'President', 'Superintendent'],
            'C Level': ['Chief Information Officer', 'CIO', 'Chief Information Security Officer', 'CISO', 'Chief Security Officer', 'CSO', 'Chief Technology Officer', 'CTO', 'Chief Operations Officer', 'COO', 'Chief Executive Officer', 'CEO', 'Chief Administrative Officer', 'CAO', 'Chief Human Resources Officer', 'CHRO', 'Chief Finance Officer', 'Chief Financial Officer', 'CFO', 'Chief Marketing Officer', 'CMO', 'Chief Product Officer', 'CPO', 'Chief Demand Officer', 'CDO', 'Chief Development Officer', 'Chief Digital Officer', 'Chief Data Officer', 'Chief Brand Officer', 'CBO', 'Chief Accounting Officer', 'CAO', 'Chief Revenue Officer', 'CRO', 'Chief Investment Officer', 'Chief Financial Planning Officer', 'CFPO', 'Chief Risk Officer', 'CRO', 'Chief Audit Executive', 'CAE', 'Chief Treasury Officer', 'CTO', 'Chief Compliance Officer', 'CCO', 'Chief Tax Officer', 'Chief Customer Officer', 'CCO', 'Chief Client Officer', 'CLO', 'Chief Customer Support Officer', 'CCSO', 'Chief Service Officer', 'CSO', 'Chief Talent Officer', 'Chief People Officer', 'CPO', 'Chief Human Resource Officer', 'CHRO', 'Chief Talent Officer', 'Chief Commercial Officer', 'CCO', 'Chief Sales Officer', 'Chief Operating Officer', 'Chief Operation Officer', 'Chief Ops Officer', 'Chief Logistics Officer', 'CLO', 'Chief Supply Chain Officer', 'CSCO', 'Chief Transportation Officer', 'Chief Insurance Officer', 'Chief Risk Officer', 'CRO', 'Chief Underwriting Officer', 'CUO', 'Chief Claims Officer', 'CCO', 'Chief Actuary Officer', 'Chief Medical Officer', 'CMO', 'Chief Health Officer', 'CHO', 'Chief Clinical Officer', 'CCO', 'Chief Nursing Officer', 'CNO', 'Chief Patient Experience Officer', 'CPEO', 'Chief Health Information Officer', 'CHIO', 'Chief Wellness Officer', 'CWO', 'Chief Pharmacy Officer', 'CPO', 'Chief Epidemiology Officer', 'Chief Academic Officer', 'Chief Education Officer', 'Chief Procurement Officer', 'Chief Sourcing Officer', 'Chief Purchasing Officer', 'Chief Legal Officer', 'CLO', 'Chief Real Estate Officer', 'CREO', 'Chief Manufacturing Officer', 'Chief Production Officer', 'Chief Quality Officer', 'CQO', 'Chief Governance Officer', 'CGO', 'Chief Hospitality Officer', 'CHO'],
            'Ownership': ['Owner', 'Founder', 'Shareholder', 'Co-founder', 'co-owner', 'Partner', 'Board Member', 'Chair', 'Advisor', 'Counsel', 'Chairman', 'Chairwoman']
        }


job_level_seniority = ["Lower Managment (Employee)", "Senior Lower Managment (Sr Employee)", "Middle Managment (Manager)", "Senior Middle Management (Sr Manager)", "Senior Management (Director)", "C Level", "Ownership"]


equal_levels_map  = {
    'Lead': ['Leader', 'Team Lead', 'Manager', 'Chief'],
    'Senior Manager': ['Senior Team Leader', 'Senior Team Lead', 'Sr Mgr', 'SrMngr', 'Sr.Mngr', 'Sr.'],
    'Assistant Director': ['Associate Director'],
    'Product Owner': ['Applicatons Owner', 'Business Owner'],
    'Analyst': ['Specialist', 'Consultant', 'Planner', 'Lawyer', 'Attorney', 'Auditor', 'Defender', 'Buyer', 'Scientist', 'Operator', 'Instructor', 'Expeditor', 'Coordinator', 'Accountant', 'Representative', 'Recruiter', 'Designer', 'Inspector', 'MD (Medical Doctor)', 'Officer', 'Secretary', 'Merchandiser', 'Trainer', 'Agent', 'Developer', 'Strategist', 'Expert', 'Technician', 'Writer', 'Professor', 'Programmer', 'Producer', 'Master', 'Associate'],
    'Director': ['Head', 'Principal', 'General manager', 'Executive Director', 'Managing Director', 'MD', 'GM', 'Controller', 'Comptroller', 'Treasurer', 'Counsel', 'Deputy director'],
    'AVP': ['Associate Vice President', 'Assistant Vice President'],
    'VP': ['Vice President'],
    'SVP': ['Senior Vice President'],
    'EVP': ['Executive Vice President'],
    'CIO': ['Chief Information Officer'],
    'CISO': ['Chief Information Security Officer'],
    'CSO': ['Chief Security Officer'],
    'CTO': ['Chief Technology Officer'],
    'COO': ['Chief Operations Officer'],
    'CEO': ['Chief Executive Officer'],
    'CHRO': ['Chief Human Resources Officer'],
    'CFO': ['Chief Finance Officer'],
    'CMO': ['Chief Marketing Officer'],
    'CPO': ['Chief Product Officer'],
    'CDO': ['Chief Demand Officer', 'Chief Development Officer', 'Chief Digital Officer', 'Chief Data Officer'],
    'Owner': ['Founder', 'Shareholder', 'Co-founder', 'Partner', 'Board Member', 'Chair', 'Advisor', 'Counsel']
}


employee_level_map = [
    'Accountant', 'Admin', 'Administrator', 'Agent', 'Analyst', 'Associate',
    'Auditor', 'Buyer', 'Coordinator', 'Defender', 'Designer', 'Developer',
    'Engineer', 'Expert', 'Inspector', 'Intern', 'MD (Medical Doctor)',
    'Officer', 'Operator', 'Operator', 'Planner', 'Producer', 'Professor',
    'Programmer', 'Recruiter', 'Representative', 'Scientist', 'Secretary',
    'Specialist', 'Strategist', 'Technician', 'Writer'
# ]

# sr_employee_level_map = [
    'Assistant Manager', 'Associate Manager',
     'Principal','Supervisor'
# ]

# manager_level_map = [
    'Applications Owner', 'Architect', 'Business Owner',
     'Lead', 'Leader', 'Manager', 'Mgr', 'Mngr',
    'Product Owner', 'Team Lead'
# ]

# sr_manager_level_map = [
    'Assistant Director', 'Associate Director',
     'Senior Manager', 'Senior Team Lead',
    'Senior Team Leader', 'Sr manager', 'Sr mngr',
    'Srmanager', 'Srmngr'
# ]

# director_level_map = [
    'AVP', 'Associate Vice President', 'Assistant Vice President',
    'Comptroller', 'Controller', 'Counsel', 'Deputy Director',
    'Director', 'EVP', 'Executive Director', 'GM',
    'General manager', 'Head', 'Managing Director',
    'President', 'Senior Director',
    'Senior Vice President', 'Sr dir', 'Sr director',
    'Srdir', 'Srdirector', 'Superintendent',
    'SVP', 'Treasurer', 'VP', 'Vice President'
# ]

# ownership_level_map = [
    'Advisor', 'Board Member', 'Chair', 'Chairman', 'Chairwoman',
    'Co-founder', 'Founder', 'Owner', 'Partner',
    'Shareholder', 'co-owner', 'Counsel'
# ]

# c_level_map = [
    'Chief Academic Officer',
    'Chief Accounting Officer',
    'Chief Actuary Officer',
    'Chief Administrative Officer',
    'Chief Analytics Officer',
    'Chief Audit Executive',
    'Chief Brand Officer',
    'Chief Claims Officer',
    'Chief Clinical Officer',
    'Chief Commercial Officer',
    'Chief Compliance Officer',
    'Chief Customer Officer',
    'Chief Customer Support Officer',
    'Chief Data Officer',
    'Chief Demand Officer',
    'Chief Development Officer',
    'Chief Digital Officer',
    'Chief Education Officer',
    'Chief Engineering Officer',
    'Chief Epidemiology Officer',
    'Chief Executive Officer',
    'Chief Financial Officer',
    'Chief Financial Planning Officer',
    'Chief Governance Officer',
    'Chief Health Information Officer',
    'Chief Health Officer',
    'Chief Hospitality Officer',
    'Chief Human Resource Officer',
    'Chief Information Officer',
    'Chief Information Security Officer',
    'Chief Investment Officer',
    'Chief Legal Officer',
    'Chief Logistics Officer',
    'Chief Manufacturing Officer',
    'Chief Marketing Officer',
    'Chief Medical Officer',
    'Chief Nursing Officer',
    'Chief Operation Officer',
    'Chief Patient Experience Officer',
    'Chief People Officer',
    'Chief Pharmacy Officer',
    'Chief Procurement Officer',
    'Chief Production Officer',
    'Chief Purchasing Officer',
    'Chief Quality Officer',
    'Chief Real Estate Officer',
    'Chief Revenue Officer',
    'Chief Risk Officer',
    'Chief Sales Officer',
    'Chief Security Officer',
    'Chief Service Officer',
    'Chief Sourcing Officer',
    'Chief Supply Chain Officer',
    'Chief Talent Officer',
    'Chief Tax Officer',
    'Chief Technology Officer',
    'Chief Transportation Officer',
    'Chief Treasury Officer',
    'Chief Underwriting Officer',
    'Chief Wellness Officer'
]



# updated_level_map={
#     "Employee":employee_level_map,
#     "Sr. Employee":sr_employee_level_map,
#     "Manager":manager_level_map,
#     "Sr. Manager":sr_manager_level_map,
#     "Director":director_level_map,
#     "C-level":c_level_map,
#     "Ownership":ownership_level_map
# }
job_functions = [
"Accounting",
    "Administrative",
    "Arts and Design",
    "Business Development",
    "Community and Social Services",
    "Consulting",
    "Education",
    "Engineering",
    "Entrepreneurship",
    "Finance",
    "Healthcare Services",
    "Human Resources",
    "Information Technology",
    "Legal",
    "Marketing",
    "Media and Communication",
    "Military and Protective Services",
    "Operations",
    "Product Management",
    "Purchasing",
    "Quality Assurance",
    "Real Estate",
    "Research",
    "Sales",
    "Customer Success and Support"
]


def level_match(job_title):
    prompt = f"""
    1.translate the job_title in  with its meaning
    2.give me the most similar standard level from job_title to follow  job level range.
    3.give me the most similar standard function from job_title to follow job function range.
    Allowed job level keywords:
    {employee_level_map}
    Allowed job functions:
    {job_functions}

    Job Title:
    "{job_title}"

    Output JSON only:
    {{
    "job_title": "",
    "translated_title": "",
    "standard_level": "",
    "standard_function":"",
    }}
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            temperature=0,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": "You are a strict job title standard engine."},
                {"role": "user", "content": prompt}
            ]
        )
        
        result = response.choices[0].message.content.strip()
        print(result)
        result = json.loads(result)
        return result
    except Exception as e:
        print(str(e))
        
job_titles = [
    "Head of Infrastructure",
    ]
for job_title in job_titles:
    # print(f"{job_title}-------------------{level_match(job_title)}")
    level_match(job_title)