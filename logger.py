import sys

try:
    import syslog
except ImportError:
    syslog = None  # Not available on Windows

class Logger(object):
    def __init__(self, file):
        self.file = file

    def log(self, message):
        self.file.write(message + '\n')
        self.file.flush()
        
 
class SocketLogger(Logger):
    def __init__(self, sock):
        self.sock = sock
        
    def log(self, message):
        self.sock.sendall((message + '\n').encode('utf-8'))
        
        
class SyslogLogger(Logger):
    def __init__(self, priority):
        if syslog is None:
            raise NotImplementedError("SyslogLogger is not available on Windows")
        self.priority = priority

    def log(self, message):
        syslog.syslog(self.priority, message)


class FilteredLogger(Logger):
    def __init__(self, pattern, file):
        self.pattern = pattern
        super().__init__(file)

    def log(self, message):
        if self.pattern in message:
            super().log(message)


if (__name__ == "__main__"):
    logger = FilteredLogger("ERROR", sys.stdout)
    logger.log("This is an INFO message.")
    logger.log("This is an ERROR message.")
               