# Official AWS Lambda base image for Python 3.12.
FROM public.ecr.aws/lambda/python:3.12

# Copy the handler into the directory Lambda runs code from.
COPY src/handler.py ${LAMBDA_TASK_ROOT}/

# Entry point: <file name>.<function name>
CMD ["handler.lambda_handler"]