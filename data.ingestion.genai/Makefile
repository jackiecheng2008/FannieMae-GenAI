    # Zip Lambda functions into ./dist
    DIST := dist
    LAMBDA_DIR := lambdas

   .PHONY: zip-lambdas zip-generate-sql zip-run-athena zip-publish-event clean

zip-lambdas: zip-generate-sql zip-run-athena zip-publish-event

zip-generate-sql:
	mkdir -p $(DIST)
	cd $(LAMBDA_DIR)/generate_sql && zip -r ../../$(DIST)/generate_sql.zip .

zip-run-athena:
	mkdir -p $(DIST)
	cd $(LAMBDA_DIR)/run_athena && zip -r ../../$(DIST)/run_athena.zip .

zip-publish-event:
	mkdir -p $(DIST)
	cd $(LAMBDA_DIR)/publish_delinquency_event && zip -r ../../$(DIST)/publish_delinquency_event.zip .

clean:
	rm -rf $(DIST)
