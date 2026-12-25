FROM node:22-alpine
WORKDIR /app
COPY --chown=10001:10001 index.html research-data.json app.json server.cjs ./
COPY --chown=10001:10001 weekly-seed.json* ./
ENV NODE_ENV=production PORT=8080
USER 10001:10001
EXPOSE 8080
CMD ["node", "server.cjs"]
