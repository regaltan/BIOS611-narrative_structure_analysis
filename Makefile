# 1. Build the Docker image
# This creates the "virtual computer" named 'final-project'
image:
	docker build -t final-project .

# 2. Run the analysis
# This runs your python script inside the container to make the raw plots
project:
	docker run --rm -v "$$(pwd):/work" final-project python scripts/make_figures.py

# 3. SAFETY FIRST: I have disabled the clean command
# This ensures you don't accidentally delete your annotated files.
clean:
	@echo "Clean command disabled to protect manual annotations."

# 4. Open Jupyter Lab
# Click the link that appears in the terminal to see your report
report:
	docker run --rm -p 8888:8888 -v "$$(pwd):/work" final-project