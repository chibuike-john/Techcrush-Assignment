import java.io.BufferedReader;
import java.io.File;
import java.io.FileReader;
import java.io.IOException;

public class AuditSubmissions {
    public static void main(String[] args) {
        String csvFile = "submissions.csv";
        File file = new File(csvFile);

        System.out.println("==========================================================");
        System.out.println("         TECHCRUSH VM ASSIGNMENT SUBMISSION AUDIT         ");
        System.out.println("==========================================================");

        if (!file.exists()) {
            System.out.println("No submissions found yet. Submit an entry via the web portal first!");
            return;
        }

        int count = 0;
        try (BufferedReader br = new BufferedReader(new FileReader(file))) {
            String line;
            boolean isHeader = true;

            while ((line = br.readLine()) != null) {
                if (isHeader) {
                    isHeader = false;
                    continue;
                }
                String[] data = line.split(",(?=(?:[^\"]*\"[^\"]*\")*[^\"]*$)");
                if (data.length >= 5) {
                    count++;
                    System.out.println("Record #" + count);
                    System.out.println("  Name      : " + data[1]);
                    System.out.println("  Course    : " + data[2]);
                    System.out.println("  Repo URL  : " + data[3]);
                    System.out.println("  Date      : " + data[4]);
                    System.out.println("  Logged At : " + data[0]);
                    System.out.println("----------------------------------------------------------");
                }
            }
            System.out.println("Total Verified Submissions: " + count);
        } catch (IOException e) {
            System.out.println("Error reading submissions file: " + e.getMessage());
        }
    }
}
