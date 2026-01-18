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
RUN npx nuxi cleanup && npm run build

FROM node:24.12-alpine3.23 AS production

WORKDIR /app

# Set environment variables for production
ENV NODE_ENV=production
ENV HOST=0.0.0.0
ENV PORT=3000

# Nuxt 3+ uses Nitro to bundle everything into the .output directory.
# Copy ONLY the .output folder to keep the image lightweight.
COPY --from=build /src/.output /app/.output

# Nuxt typically exposes port 3000
EXPOSE 3000

# Run the standalone Nitro server (no npm/node_modules needed here)
CMD ["node", ".output/server/index.mjs"]
