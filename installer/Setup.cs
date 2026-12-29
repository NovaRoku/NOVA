using System;
using System.IO;
using System.Diagnostics;
using System.Reflection;
using System.Windows.Forms;
class NovaSetup {
    [STAThread]
    static int Main(string[] args) {
        string dir = Path.Combine(Path.GetTempPath(),"NovaSetup-"+Guid.NewGuid().ToString("N"));
        try {
            Directory.CreateDirectory(dir);
            string path = Path.Combine(dir,"NovaSetup.cmd");
            using (Stream src = Assembly.GetExecutingAssembly().GetManifestResourceStream("NovaSetup.cmd"))
            using (FileStream dest = new FileStream(path, FileMode.CreateNew)) {src.CopyTo(dest);}
            if(args.Length==1 && args[0]=="--verify") return File.ReadAllText(path).Contains("Nova_PC_9_23_1.novapcupdate")?0:1;
            string cmd=Path.Combine(Environment.SystemDirectory,"cmd.exe");
            ProcessStartInfo start=new ProcessStartInfo(cmd,"/d /c NovaSetup.cmd");
            start.UseShellExecute=false;
            start.WorkingDirectory=dir;
            using (Process p=Process.Start(start)){p.WaitForExit();return p.ExitCode;}
        } catch(Exception e) {
            MessageBox.Show(e.Message,"Nova Setup",MessageBoxButtons.OK,MessageBoxIcon.Error);
            return 1;
        } finally {
            try {File.Delete(Path.Combine(dir,"NovaSetup.cmd"));Directory.Delete(dir);} catch(IOException){}
        }
    }
}
