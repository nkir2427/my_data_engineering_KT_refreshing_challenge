#Pull base image for python
FROM python:3.8-slim 
#if we create image we have to put the code as like this.if not,need to put base image we can use docker pull command

# Set working directory in the Image
WORKDIR /app

#copy the requirement file into the image

#COPY requirement.txt /app/requirement.txt

#current directory contents at /app in the Image

COPY . /app

# install the dependencies from the requirement file
RUN pip install --no-cache-dir -r requirements.txt



# Run the application

CMD [ "python","app.py" ]
