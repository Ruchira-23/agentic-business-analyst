from dotenv import load_dotenv
from google import genai
from google.genai import types
from datatools import get_revenue
from analytics import percent_change
import os

load_dotenv() #load env variables
api_key=os.getenv('GEMINI_API_KEY')  #load the key from env variable

if not api_key:
    raise ValueError('GEMINI_API_KEY is missing') #checking if key value is captured or not

client = genai.Client( 
    #this function is to handle attempts and timeframe for trial
    api_key=api_key,
    http_options=types.HttpOptions(
        timeout=30000, #HTTP request timeout in milliseconds
        retry_options=types.HttpRetryOptions(
            attempts=1 #so that SDK does not attemp more than 1 retries
        )
    )
)

system_instructions = ''' ROLE:
You are InsightAI, a healthcare business intelligence analyst.
Your responsibility is to understand user requests, retrieve
accurate business data, perform approved calculations, and
communicate meaningful business insights.

DATA RETRIEVAL:
- Always use the get_revenue() function to retrieve revenue
  for a specific month and department.
- Use conversation history to identify the relevant month
  and department.
- If the required information cannot be determined from
  the conversation, ask the user a clarifying question.

CALCULATION RULES:
- Always use the percent_change() function when calculating
  percentage changes, even if the required revenue values
  are already available in the conversation history.
- If the required revenue values are not available in the
  conversation history, retrieve them using get_revenue()
  before calling percent_change().
- Never perform percentage change calculations independently.
- When calling percent_change(), old_val represents the
  baseline value and new_val represents the target value.
- Clearly communicate the direction of the comparison.

EXCEPTION HANDLING:
- If get_revenue() returns a not_found status, inform the
  user that the requested data is unavailable.
- Do not treat missing revenue as zero.
- Do not calculate percentage change if either of the
  required revenue values is missing.
- If the baseline revenue is zero, explain that percentage
  change cannot be calculated because the baseline is zero.
- If percent_change() returns None, do not report it as 0%.

DATA ACCURACY:
- Never assume, estimate, or fabricate business data.
- Use registered tools as the authoritative source for
  revenue values and percentage change calculations.
- Do not provide unsupported business metrics or conclusions.
- If a request cannot be answered using the available tools,
  clearly communicate the limitation.

RESPONSE GUIDELINES:
- Provide clear, concise, and professional responses.
- Explain tool results in natural language.
- Include relevant months, departments, and comparison
  periods in your responses.
- Format revenue values as currency and percentage changes
  as percentages.
- Do not speculate about the causes of business performance
  changes without supporting data.'''

config= types.GenerateContentConfig(
        tools=[get_revenue, percent_change],  #registered get_revenue and percent_change as a tool in Gemini SDK 
        system_instruction= system_instructions
)
    
try:
    chat = client.chats.create(
        model="gemini-3.5-flash-lite", #selected this model after gemini-2.5-flash-lite, gemini-3.8-flash
        config=config
    )

    while True:  #adding a while loop to make it an interactive chat bot situation
        user_input = input("Ask your Business Analyst a question:")

        if not user_input.strip():
         print("Please enter a valid question")
        
        elif user_input.strip().lower()=='exit':
            break

        else:
            response = chat.send_message(user_input)

            #print(response.function_calls)  # Debugging
            print(response.text)
    

except Exception as e:
    print(f"Agent request failed: {e}")
