class AQIAgent:

    def __init__(self):
        self.state = None

    # Sensor: Perceives AQI value from environment
    def perceive(self, aqi_value):
        self.state = aqi_value

    # Agent Function: Decide action based on AQI level
    def act(self):

        if self.state <= 50:
            return "Air Quality is Good. Normal outdoor activities allowed."

        elif self.state <= 100:
            return "Air Quality is Moderate. Sensitive people should limit outdoor activity."

        elif self.state <= 150:
            return "Unhealthy for Sensitive Groups. Wear a mask outside."

        elif self.state <= 200:
            return "Unhealthy. Reduce outdoor activities."

        elif self.state <= 300:
            return "Very Unhealthy. Stay indoors."

        else:
            return "Hazardous. Avoid going outside completely."


# Environment Simulation
def environment():
    agent = AQIAgent()

    aqi = int(input("Enter current AQI value: "))

    agent.perceive(aqi)      # Sensor input
    action = agent.act()     # Agent decision

    print("Agent Decision:", action)


environment()