#!/bin/bash

# Check if environment file parameter is provided
if [ -z "$1" ]; then
    echo "Usage: $0 <env-file>"
    echo "Example: $0 .env.staging"
    echo "         $0 .env.production"
    exit 1
fi

ENV_FILE=$1

# Load environment variables from specified env file
if [ ! -f "$ENV_FILE" ]; then
    echo "Error: Environment file '$ENV_FILE' not found!"
    exit 1
fi

# Export all variables from env file
set -a
source "$ENV_FILE"
set +a

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored messages
print_message() {
    local color=$1
    local message=$2
    echo -e "${color}${message}${NC}"
}

# Function to execute remote commands
execute_remote() {
    local command=$1
    sshpass -p "$SERVER_PASSWORD" ssh -o StrictHostKeyChecking=no "${SERVER_USER}@${SERVER_IP}" "$command"
}

# Function to copy files
copy_file() {
    local source=$1
    local destination=$2
    sshpass -p "$SERVER_PASSWORD" scp -o StrictHostKeyChecking=no "$source" "${SERVER_USER}@${SERVER_IP}:${destination}"
}

# Function to copy directories
copy_directory() {
    local source=$1
    local destination=$2
    sshpass -p "$SERVER_PASSWORD" scp -r -o StrictHostKeyChecking=no "$source" "${SERVER_USER}@${SERVER_IP}:${destination}"
}

print_message "$YELLOW" "=========================================="
print_message "$YELLOW" "Starting Deployment Process"
print_message "$YELLOW" "Environment: $ENV_FILE"
print_message "$YELLOW" "=========================================="

# Step 1: Copy Nginx Configuration
if [ -n "$LOCAL_NGINX_CONF" ] && [ -n "$REMOTE_NGINX_CONF" ]; then
    print_message "$GREEN" "\n[1/6] Copying Nginx configuration..."
    if copy_file "$LOCAL_NGINX_CONF" "$REMOTE_NGINX_CONF"; then
        print_message "$GREEN" "✓ Nginx configuration copied successfully"
    else
        print_message "$RED" "✗ Failed to copy Nginx configuration"
        exit 1
    fi
fi

# Step 2: Copy Frontend
print_message "$GREEN" "\n[2/6] Copying frontend files..."
if copy_directory "$LOCAL_FRONTEND_PATH" "$REMOTE_BASE_PATH/"; then
    print_message "$GREEN" "✓ Frontend files copied successfully"
else
    print_message "$RED" "✗ Failed to copy frontend files"
    exit 1
fi

# Step 3: Copy Backend
print_message "$GREEN" "\n[3/6] Copying backend files..."
if copy_directory "$LOCAL_BACKEND_PATH" "$REMOTE_BASE_PATH/"; then
    print_message "$GREEN" "✓ Backend files copied successfully"
else
    print_message "$RED" "✗ Failed to copy backend files"
    exit 1
fi

# Step 4: Copy Compose Files
print_message "$GREEN" "\n[4/6] Copying compose files..."
for compose_file in $COMPOSE_FILES; do
    if [ -f "$LOCAL_COMPOSE_PATH/$compose_file" ]; then
        if copy_file "$LOCAL_COMPOSE_PATH/$compose_file" "$REMOTE_BASE_PATH/"; then
            print_message "$GREEN" "✓ Copied $compose_file"
        else
            print_message "$RED" "✗ Failed to copy $compose_file"
            exit 1
        fi
    else
        print_message "$YELLOW" "⚠ File not found: $LOCAL_COMPOSE_PATH/$compose_file"
    fi
done

# Step 5: Build and Start Containers
print_message "$GREEN" "\n[5/6] Building and starting containers..."

# Build compose file arguments
COMPOSE_ARGS=""
for compose_file in $COMPOSE_FILES; do
    COMPOSE_ARGS="$COMPOSE_ARGS -f $compose_file"
done

DOCKER_COMMAND="cd $REMOTE_BASE_PATH && docker compose $COMPOSE_ARGS up --build -d"

if execute_remote "$DOCKER_COMMAND"; then
    print_message "$GREEN" "✓ Containers built and started successfully"
else
    print_message "$RED" "✗ Failed to build and start containers"
    exit 1
fi

# Step 6: Restart Nginx Container
if [ -n "$NGINX_CONTAINER_NAME" ]; then
    print_message "$GREEN" "\n[6/6] Restarting Nginx container..."
    
    if execute_remote "docker stop $NGINX_CONTAINER_NAME"; then
        print_message "$GREEN" "✓ Nginx container stopped"
    else
        print_message "$YELLOW" "⚠ Failed to stop Nginx container (it may not be running)"
    fi
    
    if execute_remote "docker start $NGINX_CONTAINER_NAME"; then
        print_message "$GREEN" "✓ Nginx container started"
    else
        print_message "$RED" "✗ Failed to start Nginx container"
        exit 1
    fi
fi

print_message "$YELLOW" "\n=========================================="
print_message "$GREEN" "Deployment completed successfully!"
print_message "$YELLOW" "=========================================="