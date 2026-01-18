# The Hifdh Group

## Guidelines for deployment

### Pre-Req
- You have SSH access to the server
- nginx is running on server through containers

### Copy nginx configuration file for the project
```bash
# For password-based SSH
 sshpass -p "passwordofserver" scp ./path/to/local/nginx.conf user@xxx.xxx.xxx.xxx:/path/to/nginx/config/on/server
```

### Copy the FE, BE and compose files
```bash
 sshpass -p "passwordofserver" scp -r frontend user@xxx.xxx.xxx.xxx:/home/user/thequranhub/
 sshpass -p "passwordofserver" scp -r backend user@xxx.xxx.xxx.xxx:/home/user/thequranhub/
 sshpass -p "passwordofserver" scp -r compose.stg.yml user@xxx.xxx.xxx.xxx:/home/user/thequranhub/
 sshpass -p "passwordofserver" scp -r compose.stg.override.yml user@xxx.xxx.xxx.xxx:/home/user/thequranhub/
```

### Run on Server
```bash
docker compose -f compose.stg.yml -f compose.stg.override.yml up --build -d
```