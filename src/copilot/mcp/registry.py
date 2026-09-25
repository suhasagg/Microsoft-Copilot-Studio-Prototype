class MCPRegistry:
 def __init__(self):self.servers={}
 def register(self,name,url,allowed_tools):self.servers[name]={"url":url,"allowed_tools":set(allowed_tools)}
 def permits(self,name,tool):return name in self.servers and tool in self.servers[name]["allowed_tools"]
