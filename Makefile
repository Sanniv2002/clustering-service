PROTO_DIR := proto
OUT_DIR := proto

PROTO_FILES := $(shell find $(PROTO_DIR) -name "*.proto")

.PHONY: proto clean

proto:
	@echo "Generating gRPC Python files..."
	@mkdir -p $(OUT_DIR)
	python -m grpc_tools.protoc \
		-I $(PROTO_DIR) \
		--python_out=$(OUT_DIR) \
		--grpc_python_out=$(OUT_DIR) \
		$(PROTO_FILES)
	@echo "Done."

clean:
	@echo "Cleaning generated proto files..."
	rm -rf $(OUT_DIR)

dev:
	watchfiles "python main.py"

prod:
	python main.py