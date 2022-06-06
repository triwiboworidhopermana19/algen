const logDev = (level, message, ...optionalParams) => {
  if (
    process.env.NODE_ENV !== "production" ||
    process.env.VUE_APP_NODE_ENV !== "production"
  ) {
    if (level === "log") {
      console.log(message, optionalParams);
    }

    switch (level) {
      case "log":
        console.log(message, optionalParams);
        break;
      case "debug":
        console.debug(message, optionalParams);
        break;
      case "error":
        console.error(message, optionalParams);
        break;
      default:
        break;
    }
  }
};

export { logDev };
