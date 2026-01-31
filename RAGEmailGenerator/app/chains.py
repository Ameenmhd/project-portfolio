import os
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException  # <-- Added missing import
from dotenv import load_dotenv

# Call the function to load environment variables
load_dotenv()

class Chain:
    def __init__(self):
        self.llm = ChatGroq(
            model="llama3-70b-8192",
            temperature=0,
            groq_api_key=os.getenv("GROQ_API_KEY")
        )
        
    # Renamed to match the method name used in the Streamlit app
    def extract_jobs(self, cleaned_text):
        prompt_extract = PromptTemplate.from_template(
            """### SCRAPED TEXT FROM WEBSITE:
        {page}
        ### INSTRUCTION
        The scraped text is from the career page of a website.
        Your job is to extract the job postings and return them in JSON format containing
        the following keys: "role", "experience", "skills", and "description".
        Only return a valid JSON list.
        ### VALID JSON (NO PREAMBLE):"""  # <-- Fixed unclosed multiline string and typo
        )
        chain_extract = prompt_extract | self.llm
        res = chain_extract.invoke(input={"page": cleaned_text})

        try:
            json_parser = JsonOutputParser()
            res_json = json_parser.parse(res.content)
        except OutputParserException as e:
            # Added a more informative error message
            raise OutputParserException(f"Failed to parse JSON from LLM output. Error: {e}")
            
        return res_json if isinstance(res_json, list) else [res_json]
    
    # Renamed to match the method name used in the Streamlit app
    def write_mail(self, job, links):
        prompt_email = PromptTemplate.from_template(
        """### JOB DESCRIPTION:
        {job_description}
                
        ### INSTRUCTION:
        You are Ram, a business development executive at ABC. ABC is an AI & Software Consulting company dedicated to facilitating
        the seamless integration of business processes through automated tools. 
        Over our experience, we have empowered numerous enterprises with tailored solutions, fostering scalability, 
        process optimization, cost reduction, and heightened overall efficiency. 
        Your job is to write a cold email to the client regarding the job mentioned above describing the capability of AtliQ 
        in fulfilling their needs.
        Also add the most relevant ones from the following links to showcase ABC's portfolio: {link_list}
        Remember you are Ram, BDE at ABC. 
        Do not provide a preamble.
        ### EMAIL (NO PREAMBLE):"""
                )

        chain_email = prompt_email | self.llm
        res = chain_email.invoke(input={"job_description": str(job), "link_list": links})
        return res.content

if __name__ == "__main__":
    # This will now correctly print the key if your .env file is set up
    print(os.getenv("GROQ_API_KEY"))