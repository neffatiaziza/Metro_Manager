# Software Engineering Project
## Metro Manager 

1. **Technologies** 
	- Django 
    	- Backend 
      	- FrontEnd
	- MySQL (Database)
	- Third Parties: 
    	- ***To be updated***
2. **Architecture** 
   The project is composed of 3 main directories
   - metro_manager: This contains the settings and urls of the django project, it presents an entry point  
   - modules: this contains the directories containing the code implementation for each module from the project division
     - In each module we have a classic django app structure withe a templates folder that contains a folder with the module name in which the html templates should be implemented for each module
     - *This architecture of modules allows the implementation of every module in a standalone way without affecting other modules, which removes the need for an integration with other modules or code*
   - app_models: This should contain every Model presenting the database in the web application and should serve the models for the standalone modules 
   
3. **Rules of use**
   1. Every member should create a git branch with his name
   2. Every member should have changes only on his module when commiting or pushing 
   3. Changes to the app_modules, metro_manager or any external directory should be made in a cooperative way

4. **Virtual Envrironement**
   The python virtual environement version and info  
```
	implementation = CPython
	version_info = 3.9.6.final.0
	virtualenv = 20.24.5
```  


###### *Last Change 07/10/24*