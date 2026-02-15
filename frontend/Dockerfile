FROM node:24.12-alpine3.23 AS base

WORKDIR /src

COPY package*.json .

RUN npm install

FROM base AS dev

WORKDIR /src

EXPOSE 3000

CMD [ "npm", "run", "dev" ]

FROM base AS build
# Copy all source files and build the Nuxt application
WORKDIR /src
COPY . .
RUN npx nuxi cleanup && npm run generate

FROM nginx:alpine AS production

# Copy custom nginx config
COPY nginx.conf /etc/nginx/nginx.conf

# Copy the static files from the build stage
COPY --from=build /src/.output/public /usr/share/nginx/html

# Expose port 80
EXPOSE 80

# Start nginx
CMD ["nginx", "-g", "daemon off;"]