using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Linq;

namespace QA.Agents
{
    /// <summary>
    /// Tool executor for file operations and command execution
    /// </summary>
    public class ToolExecutor
    {
        private readonly string _workspaceDir;
        private readonly List<string> _commandHistory;

        public ToolExecutor(string workspaceDir = ".")
        {
            _workspaceDir = Path.GetFullPath(workspaceDir);
            _commandHistory = new List<string>();
        }

        public List<ToolDefinition> GetAvailableTools()
        {
            return new List<ToolDefinition>
            {
                new ToolDefinition
                {
                    Name = "read_file",
                    Description = "Read contents of a file",
                    Usage = "read_file(file_path='path/to/file')"
                },
                new ToolDefinition
                {
                    Name = "write_file",
                    Description = "Write content to a file",
                    Usage = "write_file(file_path='path/to/file', content='...')"
                },
                new ToolDefinition
                {
                    Name = "edit_file",
                    Description = "Replace text in a file",
                    Usage = "edit_file(file_path='file', old_text='...', new_text='...')"
                },
                new ToolDefinition
                {
                    Name = "run_command",
                    Description = "Execute a shell command",
                    Usage = "run_command(command='npm test')"
                },
                new ToolDefinition
                {
                    Name = "list_directory",
                    Description = "List files in a directory",
                    Usage = "list_directory(directory='.', pattern='*')"
                },
                new ToolDefinition
                {
                    Name = "search_files",
                    Description = "Search for text in files",
                    Usage = "search_files(pattern='TODO', file_pattern='*.cs')"
                }
            };
        }

        public ToolResult ExecuteTool(string toolName, Dictionary<string, object> args)
        {
            try
            {
                return toolName switch
                {
                    "read_file" => ReadFile(GetArg<string>(args, "file_path")),
                    "write_file" => WriteFile(GetArg<string>(args, "file_path"), GetArg<string>(args, "content")),
                    "edit_file" => EditFile(GetArg<string>(args, "file_path"), GetArg<string>(args, "old_text"), GetArg<string>(args, "new_text")),
                    "run_command" => RunCommand(GetArg<string>(args, "command")),
                    "list_directory" => ListDirectory(GetArg<string>(args, "directory", "."), GetArg<string>(args, "pattern", "*")),
                    "search_files" => SearchFiles(GetArg<string>(args, "pattern"), GetArg<string>(args, "directory", "."), GetArg<string>(args, "file_pattern", "*")),
                    _ => new ToolResult { Success = false, Error = $"Unknown tool: {toolName}" }
                };
            }
            catch (Exception ex)
            {
                return new ToolResult { Success = false, Error = ex.Message };
            }
        }

        private ToolResult ReadFile(string filePath)
        {
            try
            {
                var fullPath = Path.GetFullPath(Path.Combine(_workspaceDir, filePath));

                // Security check
                if (!fullPath.StartsWith(_workspaceDir))
                {
                    return new ToolResult { Success = false, Error = "Access denied: File outside workspace" };
                }

                var content = File.ReadAllText(fullPath);

                return new ToolResult
                {
                    Success = true,
                    Data = new Dictionary<string, object>
                    {
                        ["file_path"] = filePath,
                        ["content"] = content,
                        ["total_lines"] = content.Split('\n').Length
                    }
                };
            }
            catch (FileNotFoundException)
            {
                return new ToolResult { Success = false, Error = $"File not found: {filePath}" };
            }
            catch (Exception ex)
            {
                return new ToolResult { Success = false, Error = ex.Message };
            }
        }

        private ToolResult WriteFile(string filePath, string content)
        {
            try
            {
                var fullPath = Path.GetFullPath(Path.Combine(_workspaceDir, filePath));

                if (!fullPath.StartsWith(_workspaceDir))
                {
                    return new ToolResult { Success = false, Error = "Access denied: File outside workspace" };
                }

                var directory = Path.GetDirectoryName(fullPath);
                if (!Directory.Exists(directory))
                {
                    Directory.CreateDirectory(directory);
                }

                File.WriteAllText(fullPath, content);

                return new ToolResult
                {
                    Success = true,
                    Data = new Dictionary<string, object>
                    {
                        ["file_path"] = filePath,
                        ["bytes_written"] = System.Text.Encoding.UTF8.GetByteCount(content)
                    }
                };
            }
            catch (Exception ex)
            {
                return new ToolResult { Success = false, Error = ex.Message };
            }
        }

        private ToolResult EditFile(string filePath, string oldText, string newText)
        {
            try
            {
                var readResult = ReadFile(filePath);
                if (!readResult.Success)
                {
                    return readResult;
                }

                var content = readResult.Data["content"].ToString();

                if (!content.Contains(oldText))
                {
                    return new ToolResult
                    {
                        Success = false,
                        Error = "Text not found in file. Make sure the old_text matches exactly."
                    };
                }

                var newContent = content.Replace(oldText, newText);
                return WriteFile(filePath, newContent);
            }
            catch (Exception ex)
            {
                return new ToolResult { Success = false, Error = ex.Message };
            }
        }

        private ToolResult RunCommand(string command)
        {
            try
            {
                _commandHistory.Add(command);

                var process = new Process
                {
                    StartInfo = new ProcessStartInfo
                    {
                        FileName = "cmd.exe",
                        Arguments = $"/c {command}",
                        WorkingDirectory = _workspaceDir,
                        RedirectStandardOutput = true,
                        RedirectStandardError = true,
                        UseShellExecute = false,
                        CreateNoWindow = true
                    }
                };

                process.Start();
                var stdout = process.StandardOutput.ReadToEnd();
                var stderr = process.StandardError.ReadToEnd();
                process.WaitForExit();

                return new ToolResult
                {
                    Success = process.ExitCode == 0,
                    Data = new Dictionary<string, object>
                    {
                        ["command"] = command,
                        ["stdout"] = stdout,
                        ["stderr"] = stderr,
                        ["return_code"] = process.ExitCode
                    }
                };
            }
            catch (Exception ex)
            {
                return new ToolResult { Success = false, Error = ex.Message };
            }
        }

        private ToolResult ListDirectory(string directory, string pattern)
        {
            try
            {
                var fullPath = Path.GetFullPath(Path.Combine(_workspaceDir, directory));

                if (!fullPath.StartsWith(_workspaceDir))
                {
                    return new ToolResult { Success = false, Error = "Access denied: Directory outside workspace" };
                }

                var files = Directory.GetFiles(fullPath, pattern)
                    .Select(f => new FileInfo(f))
                    .Select(fi => new Dictionary<string, object>
                    {
                        ["name"] = fi.Name,
                        ["path"] = Path.GetRelativePath(_workspaceDir, fi.FullName),
                        ["size"] = fi.Length
                    })
                    .ToList();

                var dirs = Directory.GetDirectories(fullPath, pattern)
                    .Select(d => new DirectoryInfo(d))
                    .Select(di => new Dictionary<string, object>
                    {
                        ["name"] = di.Name,
                        ["path"] = Path.GetRelativePath(_workspaceDir, di.FullName)
                    })
                    .ToList();

                return new ToolResult
                {
                    Success = true,
                    Data = new Dictionary<string, object>
                    {
                        ["directory"] = directory,
                        ["files"] = files,
                        ["directories"] = dirs,
                        ["total"] = files.Count + dirs.Count
                    }
                };
            }
            catch (Exception ex)
            {
                return new ToolResult { Success = false, Error = ex.Message };
            }
        }

        private ToolResult SearchFiles(string pattern, string directory, string filePattern)
        {
            try
            {
                var fullPath = Path.GetFullPath(Path.Combine(_workspaceDir, directory));
                var matches = new List<Dictionary<string, object>>();

                foreach (var file in Directory.GetFiles(fullPath, filePattern, SearchOption.AllDirectories))
                {
                    try
                    {
                        var lines = File.ReadAllLines(file);
                        for (int i = 0; i < lines.Length; i++)
                        {
                            if (lines[i].Contains(pattern, StringComparison.OrdinalIgnoreCase))
                            {
                                matches.Add(new Dictionary<string, object>
                                {
                                    ["file"] = Path.GetRelativePath(_workspaceDir, file),
                                    ["line"] = i + 1,
                                    ["content"] = lines[i].Trim()
                                });

                                if (matches.Count >= 50) break;
                            }
                        }
                    }
                    catch { } // Skip files that can't be read
                }

                return new ToolResult
                {
                    Success = true,
                    Data = new Dictionary<string, object>
                    {
                        ["pattern"] = pattern,
                        ["matches"] = matches.Take(50).ToList(),
                        ["total_matches"] = matches.Count
                    }
                };
            }
            catch (Exception ex)
            {
                return new ToolResult { Success = false, Error = ex.Message };
            }
        }

        private T GetArg<T>(Dictionary<string, object> args, string key, T defaultValue = default)
        {
            if (args.TryGetValue(key, out var value))
            {
                return (T)Convert.ChangeType(value, typeof(T));
            }
            return defaultValue;
        }
    }

    public class ToolDefinition
    {
        public string Name { get; set; }
        public string Description { get; set; }
        public string Usage { get; set; }
    }

    public class ToolResult
    {
        public bool Success { get; set; }
        public string Error { get; set; }
        public Dictionary<string, object> Data { get; set; } = new();
    }
}
