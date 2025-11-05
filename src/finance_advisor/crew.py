from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from finance_advisor.tools.custom_tool import RetirementInsightTool

from crewai_tools import SerperDevTool

search_tool = SerperDevTool()


@CrewBase
class FinanceAdvisor():
	"""FinanceAdvisor crew"""

	agents_config = 'config/agents.yaml'
	tasks_config = 'config/tasks.yaml'


	@agent
	def text_fetcher(self) -> Agent:
		return Agent(
			config=self.agents_config['text_fetcher'],
			verbose=True,
		)

	@agent
	def finance_analyst(self) -> Agent:
		return Agent(
			config=self.agents_config['finance_analyst'],
			verbose=True,
		)
	
	@task
	def fetch_text_from_url(self) -> Task:
		return Task(
			config=self.tasks_config['fetch_text_from_url'],
			tools=[RetirementInsightTool()],
		)

	@task
	def analyze_retirement_benefits(self) -> Task:
		return Task(
			config=self.tasks_config['analyze_retirement_benefits'],
		)
	

	# @task
	# def provide_recommendations(self) -> Task:
	# 	return Task(
	# 		config=self.tasks_config['provide_recommendations'],
	# 	)
	
	# @task
	# def create_action_plan(self) -> Task:
	# 	return Task(
	# 		config=self.tasks_config['create_action_plan'],
	# 		llm = "watsonx/ibm/granite-3-8b-instruct",
	# 		output_file='report.md'
	# 	)

	@crew
	def crew(self) -> Crew:
		"""Creates the FinanceAdvisor crew"""
		return Crew(
			agents=self.agents, # Automatically created by the @agent decorator
			tasks=self.tasks, # Automatically created by the @task decorator
			process=Process.sequential,
			verbose=True,
		)
