// logger.ts

/**
 * Logger utility for the Todo List application.
 * Provides methods for logging messages at different levels.
 */
export class Logger {
  private static instance: Logger;
  private logLevel: LogLevel = LogLevel.INFO;

  private constructor() {}

  /**
   * Get the singleton instance of the Logger.
   */
  public static getInstance(): Logger {
    if (!Logger.instance) {
      Logger.instance = new Logger();
    }
    return Logger.instance;
  }

  /**
   * Set the log level for the logger.
   * @param level The log level to set.
   */
  public setLogLevel(level: LogLevel): void {
    this.logLevel = level;
  }

  /**
   * Log a debug message.
   * @param message The message to log.
   * @param ...args Additional arguments to log.
   */
  public debug(message: string, ...args: any[]): void {
    if (this.logLevel <= LogLevel.DEBUG) {
      console.debug(`[DEBUG] ${message}`, ...args);
    }
  }

  /**
   * Log an info message.
   * @param message The message to log.
   * @param ...args Additional arguments to log.
   */
  public info(message: string, ...args: any[]): void {
    if (this.logLevel <= LogLevel.INFO) {
      console.info(`[INFO] ${message}`, ...args);
    }
  }

  /**
   * Log a warning message.
   * @param message The message to log.
   * @param ...args Additional arguments to log.
   */
  public warn(message: string, ...args: any[]): void {
    if (this.logLevel <= LogLevel.WARN) {
      console.warn(`[WARN] ${message}`, ...args);
    }
  }

  /**
   * Log an error message.
   * @param message The message to log.
   * @param ...args Additional arguments to log.
   */
  public error(message: string, ...args: any[]): void {
    if (this.logLevel <= LogLevel.ERROR) {
      console.error(`[ERROR] ${message}`, ...args);
    }
  }
}

/**
 * Enum representing different log levels.
 */
export enum LogLevel {
  DEBUG,
  INFO,
  WARN,
  ERROR,
}

// Export a default instance of the logger
export default Logger.getInstance();